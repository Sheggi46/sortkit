from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from sortkit import run


class SortTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.src = self.root / "Отчёт.PDF"
        self.src.write_bytes(b"report")
        self.dst = self.root / "Documents" / self.src.name

    def test_preview(self):
        run(self.root)
        self.assertEqual(list(self.root.iterdir()), [self.src])

    def test_roundtrip(self):
        run(self.root, apply=True)
        self.assertFalse(self.src.exists())
        self.assertEqual(self.dst.read_bytes(), b"report")
        with self.assertRaises(ValueError):
            run(self.root, apply=True)
        run(self.root, undo=True)
        self.assertEqual(self.src.read_bytes(), b"report")

    def test_collision(self):
        self.dst.parent.mkdir()
        self.dst.write_bytes(b"old")
        run(self.root, apply=True)
        self.assertEqual(self.dst.read_bytes(), b"old")
        self.assertTrue(self.src.exists())

    def test_modified(self):
        run(self.root, apply=True)
        self.dst.write_bytes(b"edited")
        run(self.root, undo=True)
        self.assertFalse(self.src.exists())

    def test_occupied_original(self):
        run(self.root, apply=True)
        self.src.write_bytes(b"new")
        run(self.root, undo=True)
        self.assertEqual(self.src.read_bytes(), b"new")
        self.assertTrue(self.dst.exists())
