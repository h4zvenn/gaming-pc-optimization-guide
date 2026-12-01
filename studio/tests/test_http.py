import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from studio import server

class HttpTests(unittest.TestCase):
    def test_api_roundtrip_and_origin(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            article = server.create_article(root, "en", "sample", "Sample")
            with patch.object(server, "ROOT", root):
                with ThreadingHTTPServer(("127.0.0.1", 0), server.Handler) as httpd:
                    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
                    thread.start()
                    origin = f"http://127.0.0.1:{httpd.server_port}"
                    def get(path):
                        with urlopen(origin + path, timeout=3) as r:
                            return json.load(r)
                    def post(path, data, token="", request_origin=origin):
                        req = Request(origin + path, json.dumps(data).encode(), headers={
                            "Content-Type": "application/json", "Origin": request_origin,
                            "X-Studio-Token": token})
                        with urlopen(req, timeout=3) as r:
                            return json.load(r)
                    try:
                        info = get("/api/catalog")
                        self.assertIn(article["key"], info["articles"])
                        body = "\n## Updated\n"
                        data = {"key": article["key"], "revision": article["revision"],
                                "body": body, "blocks": [{"type": "markdown", "raw": body}]}
                        with self.assertRaises(HTTPError) as err:
                            post("/api/article", data)
                        self.assertEqual(err.exception.code, 403)
                        with self.assertRaises(HTTPError) as err:
                            post("/api/article", data, info["token"], "http://example.invalid")
                        self.assertEqual(err.exception.code, 403)
                        updated = post("/api/article", data, info["token"])
                        loaded = get("/api/article?key=" + article["key"])
                        self.assertEqual(loaded["body"], body)
                        self.assertEqual(loaded["blocks"], data["blocks"])
                        self.assertEqual(loaded["revision"], updated["revision"])
                        with self.assertRaises(HTTPError) as err:
                            post("/api/article", data, info["token"])
                        self.assertEqual(err.exception.code, 409)
                        with self.assertRaises(HTTPError):
                            get("/api/article?key=../../README.md")
                    finally:
                        httpd.shutdown()
                        thread.join(timeout=3)
