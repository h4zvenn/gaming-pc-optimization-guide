import tempfile
import unittest
from pathlib import Path
from studio.server import catalog, load, save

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
