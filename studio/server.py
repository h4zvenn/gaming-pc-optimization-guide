"""Local-only editor for existing Jekyll articles. No Git or shell execution."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import base64
import binascii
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
MEDIA_LIMIT = 5 * 1024 * 1024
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

def media_dir(root):
    path = root / "site/assets/img/studio"
    if path.resolve() != path.absolute():
        raise ValueError("Invalid media directory")
    return path

def media_type(raw):
    if raw.startswith(b"\x89PNG\r\n\x1a\n") and len(raw) >= 33 and raw[12:16] == b"IHDR":
        return "png", "image/png"
    if raw.startswith(b"\xff\xd8\xff") and raw.endswith(b"\xff\xd9"):
        return "jpg", "image/jpeg"
    if len(raw) >= 16 and raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "webp", "image/webp"
    raise ValueError("Only PNG, JPEG and WebP images are supported")

def upload_media(root, encoded):
    if not isinstance(encoded, str):
        raise ValueError("Invalid image")
    try:
        raw = base64.b64decode(encoded, validate=True)
    except (ValueError, binascii.Error):
        raise ValueError("Invalid image encoding") from None
    if not 0 < len(raw) <= MEDIA_LIMIT:
        raise ValueError("Image exceeds 5 MiB")
    ext, _ = media_type(raw)
    name = hashlib.sha256(raw).hexdigest() + "." + ext
    with LOCK:
        directory = media_dir(root)
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / name
        if target.is_symlink():
            raise ValueError("Invalid media path")
        if not target.exists():
            tmp = None
            try:
                with tempfile.NamedTemporaryFile(dir=directory, suffix=".tmp", delete=False) as f:
                    tmp = Path(f.name)
                    f.write(raw)
                os.replace(tmp, target)
            finally:
                if tmp is not None:
                    tmp.unlink(missing_ok=True)
        elif target.read_bytes() != raw:
            raise ValueError("Media collision")
    return {"name": name, "url": "/media/" + name}

def read_media(root, name):
    if not re.fullmatch(r"[a-f0-9]{64}\.(png|jpg|webp)", name):
        raise ValueError("Invalid media path")
    path = media_dir(root) / name
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MEDIA_LIMIT:
        raise ValueError("Image unavailable")
    raw = path.read_bytes()
    ext, mime = media_type(raw)
    if name != hashlib.sha256(raw).hexdigest() + "." + ext:
        raise ValueError("Image changed")
    return raw, mime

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
            if url.path == "/api/media":
                return self.reply(200, {"images": [p.name for p in sorted(media_dir(ROOT).glob("*")) if p.is_file() and not p.is_symlink() and re.fullmatch(r"[a-f0-9]{64}\.(png|jpg|webp)", p.name)]})
            if url.path.startswith("/media/"):
                raw, mime = read_media(ROOT, url.path[len("/media/"):])
                return self.reply(200, raw, mime)
            files = {"/": ("index.html", "text/html"), "/app.js": ("app.js", "text/javascript"), "/blocks.js": ("blocks.js", "text/javascript"), "/style.css": ("style.css", "text/css")}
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
        if self.path not in ("/api/article", "/api/media") or self.headers.get_content_type() != "application/json":
            return self.reply(400, {"error": "Invalid request"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= (MEDIA_LIMIT * 2 if self.path == "/api/media" else LIMIT * 6):
                raise ValueError("Invalid length")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Invalid JSON")
            if self.path == "/api/media":
                return self.reply(200, upload_media(ROOT, data["image"]))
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
