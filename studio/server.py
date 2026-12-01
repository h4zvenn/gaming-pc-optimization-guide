"""Local-only editor for existing Jekyll articles. No Git or shell execution."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import hashlib
import json
import re
import secrets
import tempfile
import threading
import os

ROOT = Path(__file__).resolve().parents[1]
UI = Path(__file__).resolve().parent
LIMIT = 512 * 1024
LOCK = threading.Lock()
TOKEN = secrets.token_urlsafe(32)

def catalog(root):
    content = root / "site" / "content"
    result = {}
    for language in ("en", "ru"):
        for p in sorted((content / ("_" + language)).rglob("*.md")):
            if p.resolve() != p.absolute() or not p.is_file():
                continue
            result[p.relative_to(content).as_posix()] = p
    return result

def load(root, key):
    p = catalog(root).get(key)
    if p is None:
        raise ValueError("Unknown article")
    raw = p.read_bytes()
    if len(raw) > LIMIT:
        raise ValueError("Article exceeds editor limit")
    text = raw.decode("utf-8")
    match = re.match(r"\A---\r?\n.*?\r?\n---(?:\r?\n|$)", text, re.S)
    if not match:
        raise ValueError("Missing YAML front matter")
    header = match.group()
    return p, {"key": key, "header": header, "body": text[len(header):],
               "revision": hashlib.sha256(raw).hexdigest()}

def save(root, key, revision, body):
    if not isinstance(body, str) or "\x00" in body:
        raise ValueError("Invalid body")
    with LOCK:
        p, old = load(root, key)
        if old["revision"] != revision:
            raise RuntimeError("Article changed on disk; reload before saving")
        raw = (old["header"] + body).encode("utf-8")
        if len(raw) > LIMIT:
            raise ValueError("Article exceeds editor limit")
        if body == old["body"]:
            return old
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(dir=p.parent, suffix=".tmp", delete=False) as f:
                tmp = Path(f.name)
                f.write(raw)
            os.replace(tmp, p)
        finally:
            if tmp is not None:
                tmp.unlink(missing_ok=True)
        return load(root, key)[1]

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data, kind="application/json; charset=utf-8"):
        payload = json.dumps(data, ensure_ascii=False).encode() if kind.startswith("application/json") else data
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(payload)

    def valid_host(self):
        return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

    def do_GET(self):
        from urllib.parse import urlsplit, parse_qs
        if not self.valid_host():
            return self.reply(403, {"error": "Invalid host"})
        url = urlsplit(self.path)
        try:
            if url.path == "/api/catalog":
                return self.reply(200, {"articles": list(catalog(ROOT)), "token": TOKEN})
            if url.path == "/api/article":
                return self.reply(200, load(ROOT, parse_qs(url.query).get("key", [""])[0])[1])
            files = {"/": ("index.html", "text/html"), "/app.js": ("app.js", "text/javascript"), "/style.css": ("style.css", "text/css")}
            if url.path in files:
                name, kind = files[url.path]
                return self.reply(200, (UI / name).read_bytes(), kind + "; charset=utf-8")
            self.reply(404, {"error": "Not found"})
        except (ValueError, OSError, UnicodeError):
            self.reply(400, {"error": "Article unavailable or invalid"})

    def do_POST(self):
        origin = f"http://127.0.0.1:{self.server.server_port}"
        if not self.valid_host() or self.headers.get("Origin") != origin or not secrets.compare_digest(self.headers.get("X-Studio-Token", ""), TOKEN):
            return self.reply(403, {"error": "Invalid request origin or token"})
        if self.path != "/api/article" or self.headers.get_content_type() != "application/json":
            return self.reply(400, {"error": "Invalid request"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= LIMIT * 6:
                raise ValueError("Invalid length")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Invalid JSON")
            self.reply(200, save(ROOT, data["key"], data["revision"], data["body"]))
        except RuntimeError as e:
            self.reply(409, {"error": str(e)})
        except (ValueError, KeyError, TypeError, OSError):
            self.reply(400, {"error": "Invalid article or save failed"})

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8790)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as httpd:
        print(f"Gaming Studio: http://127.0.0.1:{httpd.server_port}")
        httpd.serve_forever()
