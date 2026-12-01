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
import subprocess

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


def atomic_write(path, raw):
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False) as f:
            tmp = Path(f.name)
            f.write(raw)
        os.replace(tmp, path)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)

def scalar(header, name):
    match = re.search(r"^" + re.escape(name) + r":[ \t]*([^\r\n]+)", header, re.M)
    return match.group(1).strip().strip("\"'") if match else ""

def metadata(root):
    result = []
    for key in catalog(root):
        try:
            _, a = load(root, key)
            result.append({"key": key, "title": scalar(a["header"], "title") or key,
                           "translation_key": scalar(a["header"], "translation_key"),
                           "permalink": scalar(a["header"], "permalink")})
        except (ValueError, OSError):
            continue
    return result

def create_article(root, language, slug, title):
    if language not in ("en", "ru") or not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug) > 60:
        raise ValueError("Invalid language or slug")
    if not isinstance(title, str) or not title.strip() or len(title) > 160 or any(ord(c) < 32 for c in title) or "{{" in title or "{%" in title:
        raise ValueError("Invalid title")
    key = f"_{language}/docs/studio-{slug}.md"
    translation = "studio-" + slug
    permalink = ("/ru" if language == "ru" else "") + "/docs/studio-" + slug + ".html"
    p = root / "site/content" / key
    with LOCK:
        if p.resolve() != p.absolute() or p.exists():
            raise ValueError("Article already exists or path invalid")
        for a in metadata(root):
            if a["permalink"] == permalink or (a["key"].startswith("_" + language + "/") and a["translation_key"] == translation):
                raise ValueError("Article identity already exists")
        p.parent.mkdir(parents=True, exist_ok=True)
        header = "\n".join(["---", "layout: doc", "title: " + json.dumps(title.strip(), ensure_ascii=False), "lang: " + language, "translation_key: " + translation, "permalink: " + permalink, "---", ""])
        with p.open("xb") as f:
            f.write((header + "\n").encode("utf-8"))
        return load(root, key)[1]

def navigation(root):
    p = root / "site/data/guide_nav.json"
    if p.resolve() != p.absolute():
        raise ValueError("Invalid navigation path")
    raw = p.read_bytes()
    if len(raw) > LIMIT:
        raise ValueError("Navigation too large")
    return p, {"groups": json.loads(raw), "revision": hashlib.sha256(raw).hexdigest()}

def valid_label(value):
    return isinstance(value, str) and 0 < len(value.strip()) <= 120 and not any(ord(c) < 32 for c in value) and not any(x in value for x in ("<", ">", "{{", "{%"))

def save_navigation(root, revision, groups):
    if not isinstance(groups, list) or not 1 <= len(groups) <= 40:
        raise ValueError("Invalid group list")
    with LOCK:
        p, old = navigation(root)
        if old["revision"] != revision:
            raise RuntimeError("Navigation changed on disk; reload")
        keys = {a["translation_key"] for a in metadata(root) if a["translation_key"]}
        ids = set()
        for g in groups:
            if not isinstance(g, dict) or set(g) != {"id", "en", "ru", "items", "icon"}:
                raise ValueError("Invalid group fields")
            gid = g["id"]
            if not isinstance(gid, str) or not re.fullmatch(r"[a-z0-9-]{1,60}", gid) or gid in ids:
                raise ValueError("Invalid or duplicate group ID")
            ids.add(gid)
            if not all(valid_label(g[k]) for k in ("en", "ru", "icon")):
                raise ValueError("Invalid group label")
            if not isinstance(g["items"], list) or len(g["items"]) > 120:
                raise ValueError("Invalid group items")
            seen = set()
            for item in g["items"]:
                if not isinstance(item, dict) or set(item) != {"key", "en", "ru"}:
                    raise ValueError("Invalid entry")
                key = item["key"]
                if not isinstance(key, str) or key not in keys or key in seen or not all(valid_label(item[k]) for k in ("en", "ru")):
                    raise ValueError("Invalid or duplicate navigation entry")
                seen.add(key)
        raw = (json.dumps(groups, ensure_ascii=False, indent=2) + "\n").encode()
        if len(raw) > LIMIT:
            raise ValueError("Navigation exceeds limit")
        if groups != old["groups"]:
            atomic_write(p, raw)
        return navigation(root)[1]



def cache_path(root, key):
    directory = root / ".studio-cache"
    if directory.resolve() != directory.absolute():
        raise ValueError("Invalid cache directory")
    path = directory / (hashlib.sha256(key.encode()).hexdigest() + ".json")
    if path.is_symlink():
        raise ValueError("Invalid cache file")
    return path

def with_blocks(root, article):
    try:
        path = cache_path(root, article["key"])
        if path.is_file() and path.stat().st_size <= LIMIT * 4:
            entry = json.loads(path.read_bytes())
            if entry.get("revision") == article["revision"] and isinstance(entry.get("blocks"), list):
                article["blocks"] = entry["blocks"]
    except (OSError, ValueError, AttributeError):
        pass
    return article

def save_blocks(root, key, revision, body, blocks):
    if not isinstance(blocks, list) or len(blocks) > 2000:
        raise ValueError("Invalid block list")
    kinds = {"markdown", "heading", "text", "warning", "code", "table", "image", "setting"}
    if any(not isinstance(b, dict) or b.get("type") not in kinds for b in blocks):
        raise ValueError("Invalid block type")
    payload = json.dumps(blocks, ensure_ascii=False).encode()
    if len(payload) > LIMIT * 3:
        raise ValueError("Block data exceeds limit")
    article = save(root, key, revision, body)
    try:
        path = cache_path(root, key)
        path.parent.mkdir(exist_ok=True)
        atomic_write(path, json.dumps({"revision": article["revision"], "blocks": blocks}, ensure_ascii=False).encode())
        article["blocks"] = blocks
    except (OSError, ValueError):
        article["cache_warning"] = True
    return article

def home(root):
    p = root / "site/data/home.json"
    if p.resolve() != p.absolute():
        raise ValueError("Invalid home path")
    raw = p.read_bytes()
    if len(raw) > LIMIT:
        raise ValueError("Home file too large")
    return p, {"content": json.loads(raw), "revision": hashlib.sha256(raw).hexdigest()}

def safe_home_value(old, new):
    # Preserve the existing schema, routes and row count. No arbitrary HTML or Liquid.
    if isinstance(old, dict):
        return isinstance(new, dict) and old.keys() == new.keys() and all(safe_home_value(old[k], new[k]) for k in old)
    if isinstance(old, list):
        return isinstance(new, list) and len(old) == len(new) and all(safe_home_value(a, b) for a, b in zip(old, new))
    if not isinstance(old, str) or not isinstance(new, str):
        return False
    if old.startswith("/"):
        return old == new
    return len(new) <= 1500 and not any(x in new for x in ("<", ">", "{{", "{%")) and not any(ord(c) < 32 for c in new)

def save_home(root, revision, content):
    with LOCK:
        p, old = home(root)
        if old["revision"] != revision:
            raise RuntimeError("Home changed on disk; reload")
        if not safe_home_value(old["content"], content):
            raise ValueError("Invalid home content or changed route/schema")
        if content != old["content"]:
            raw = (json.dumps(content, ensure_ascii=False, indent=2) + "\n").encode()
            if len(raw) > LIMIT:
                raise ValueError("Home file exceeds limit")
            atomic_write(p, raw)
        return home(root)[1]

def git_review(root):
    def run(*args):
        env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0", GIT_PAGER="cat")
        p = subprocess.run(["git", "--no-pager", "-c", "core.quotepath=false", *args],
                           cwd=root, env=env, capture_output=True, timeout=15, check=True)
        return p.stdout[:256000].decode("utf-8", errors="replace") + ("\n[truncated]" if len(p.stdout) > 256000 else "")
    return {"status": run("status", "--short"), "diff": run("diff", "--no-ext-diff", "--no-textconv", "HEAD", "--", "site"),
            "history": run("log", "-12", "--format=%h %s"), "notice": "Diff includes tracked site files only. Status lists untracked files; review them separately."}

def inventory(root):
    result = []
    for key in catalog(root):
        try:
            _, a = load(root, key)
            h = a["header"]
            result.append({"key": key, "title": scalar(h, "title"), "translation_key": scalar(h, "translation_key"),
                           "permalink": scalar(h, "permalink"), "last_checked": scalar(h, "last_checked"),
                           "links": len(re.findall(r"https?://", a["body"])), "state": "review_required"})
        except (ValueError, OSError):
            result.append({"key": key, "state": "parse_error"})
    return result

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
                return self.reply(200, {"articles": list(catalog(ROOT)), "metadata": metadata(ROOT), "token": TOKEN})
            if url.path == "/api/article":
                return self.reply(200, with_blocks(ROOT, load(ROOT, parse_qs(url.query).get("key", [""])[0])[1]))
            if url.path == "/api/home":
                return self.reply(200, home(ROOT)[1])
            if url.path == "/api/inventory":
                return self.reply(200, {"articles": inventory(ROOT)})
            if url.path == "/api/review":
                return self.reply(200, git_review(ROOT))
            if url.path == "/api/navigation":
                return self.reply(200, navigation(ROOT)[1])
            if url.path == "/api/media":
                return self.reply(200, {"images": [p.name for p in sorted(media_dir(ROOT).glob("*")) if p.is_file() and not p.is_symlink() and re.fullmatch(r"[a-f0-9]{64}\.(png|jpg|webp)", p.name)]})
            if url.path.startswith("/media/"):
                raw, mime = read_media(ROOT, url.path[len("/media/"):])
                return self.reply(200, raw, mime)
            files = {"/": ("index.html", "text/html"), "/app.js": ("app.js", "text/javascript"), "/blocks.js": ("blocks.js", "text/javascript"), "/manage.js": ("manage.js", "text/javascript"), "/review.js": ("review.js", "text/javascript"), "/style.css": ("style.css", "text/css")}
            if url.path in files:
                name, kind = files[url.path]
                return self.reply(200, (UI / name).read_bytes(), kind + "; charset=utf-8")
            self.reply(404, {"error": "Not found"})
        except (ValueError, OSError, UnicodeError, subprocess.SubprocessError):
            self.reply(400, {"error": "Article unavailable or invalid"})

    def do_POST(self):
        origin = f"http://127.0.0.1:{self.server.server_port}"
        if not self.valid_host() or self.headers.get("Origin") != origin or not secrets.compare_digest(self.headers.get("X-Studio-Token", ""), TOKEN):
            return self.reply(403, {"error": "Invalid request origin or token"})
        if self.path not in ("/api/article", "/api/media", "/api/create", "/api/navigation", "/api/home") or self.headers.get_content_type() != "application/json":
            return self.reply(400, {"error": "Invalid request"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= (MEDIA_LIMIT * 2 if self.path == "/api/media" else LIMIT * 6):
                raise ValueError("Invalid length")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Invalid JSON")
            if self.path == "/api/home":
                return self.reply(200, save_home(ROOT, data["revision"], data["content"]))
            if self.path == "/api/create":
                return self.reply(200, create_article(ROOT, data["language"], data["slug"], data["title"]))
            if self.path == "/api/navigation":
                return self.reply(200, save_navigation(ROOT, data["revision"], data["groups"]))
            if self.path == "/api/media":
                return self.reply(200, upload_media(ROOT, data["image"]))
            self.reply(200, save_blocks(ROOT, data["key"], data["revision"], data["body"], data["blocks"]))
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
