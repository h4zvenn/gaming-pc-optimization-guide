import base64
import tempfile
import unittest
from pathlib import Path
from studio.server import catalog, load, save, upload_media, read_media

class StudioTests(unittest.TestCase):
    def test_roundtrip_conflict_and_path(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            p=root/"site/content/_en/docs/example.md"
            p.parent.mkdir(parents=True)
            raw=b"---\r\ntitle: Test\r\npermalink: /docs/test.html\r\n---\r\n\r\n## Hello\r\n"
            p.write_bytes(raw)
            key="_en/docs/example.md"
            self.assertEqual(list(catalog(root)),[key])
            _, article=load(root,key)
            save(root,key,article["revision"],article["body"])
            self.assertEqual(p.read_bytes(),raw)
            save(root,key,article["revision"],"\n## Edited\n")
            self.assertTrue(p.read_bytes().startswith(article["header"].encode()))
            with self.assertRaises(RuntimeError):
                save(root,key,article["revision"],"stale")
            with self.assertRaises(ValueError):
                load(root,"../../README.md")
    def test_missing_front_matter(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            p=root/"site/content/_ru/test.md"
            p.parent.mkdir(parents=True)
            p.write_text("invalid",encoding="utf-8")
            with self.assertRaises(ValueError):
                load(root,"_ru/test.md")

    def test_media_storage_and_rejection(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            raw=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a0uUAAAAASUVORK5CYII=")
            encoded=base64.b64encode(raw).decode()
            first=upload_media(root,encoded)
            self.assertEqual(first,upload_media(root,encoded))
            self.assertEqual(read_media(root,first["name"]),(raw,"image/png"))
            with self.assertRaises(ValueError):
                upload_media(root,base64.b64encode(b"<svg></svg>").decode())
            with self.assertRaises(ValueError):
                read_media(root,"../../README.md")
            with self.assertRaises(ValueError):
                upload_media(root,"!!!")
