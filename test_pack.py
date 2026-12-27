import unittest, json, tempfile
from pack import pack, Path, ZipFile, BytesIO


class Packaging(unittest.TestCase):
    def test_example(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "test.hwt"
            self.assertEqual(pack("sample.json", out), 3)
            with ZipFile(out) as z, ZipFile(BytesIO(z.read("icons"))) as inner:
                self.assertIsNone(inner.testzip())
                self.assertEqual(len(inner.namelist()), 3)
            self.assertRaises(FileExistsError, pack, "sample.json", out)

    def test_bad_targets(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = Path(td) / "config.json"
            (cfg.parent / "sample.png").write_bytes(Path("sun.png").read_bytes())
            for keys in [["a.b", "a.b"], ["../evil"], []]:
                cfg.write_text(
                    json.dumps(
                        dict(
                            title="test",
                            version=1,
                            author="sample",
                            icons=[dict(file="sample.png", targets=keys)],
                        )
                    )
                )
                self.assertRaises(ValueError, pack, cfg, cfg.parent / "bad.hwt")
