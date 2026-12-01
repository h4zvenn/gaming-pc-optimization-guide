import base64
import tempfile
import unittest
from pathlib import Path
from studio.server import catalog, load, save, upload_media, read_media, create_article, navigation, save_navigation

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

    def test_create_and_navigation(self):
        import json
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            a=create_article(root,"en","gaming-gear","Gaming Gear")
            ru=create_article(root,"ru","gaming-gear","Игровые устройства")
            self.assertIn("permalink: /docs/studio-gaming-gear.html",a["header"])
            self.assertIn("permalink: /ru/docs/studio-gaming-gear.html",ru["header"])
            with self.assertRaises((ValueError, FileExistsError)):
                create_article(root,"en","gaming-gear","Duplicate")
            with self.assertRaises(ValueError):
                create_article(root,"en","../escape","Test")
            p=root/"site/data/guide_nav.json"
            p.parent.mkdir(parents=True)
            p.write_text("[]",encoding="utf-8")
            _, old=navigation(root)
            groups=[{"id":"gear","en":"Gaming Gear","ru":"Устройства","icon":"·","items":[{"key":"studio-gaming-gear","en":"Gear","ru":"Устройства"}]}]
            new=save_navigation(root,old["revision"],groups)
            self.assertEqual(new["groups"],groups)
            self.assertEqual(json.loads(p.read_text(encoding="utf-8")),groups)
            with self.assertRaises(RuntimeError):
                save_navigation(root,old["revision"],groups)
            groups[0]["items"][0]["key"]="nonexistent"
            with self.assertRaises(ValueError):
                save_navigation(root,new["revision"],groups)
