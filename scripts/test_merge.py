#!/usr/bin/env python3
"""Thử scripts/merge.py trên pack giả: gộp đúng, bắt xung đột. Chạy: python3 scripts/test_merge.py"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merge  # noqa: E402

META = {"pack": {"description": "x", "pack_format": 32, "supported_formats": {"min_inclusive": 18, "max_inclusive": 97},
                 "min_format": 18, "max_format": [97, 1]},
        "overlays": {"entries": [{"directory": "shine_a", "formats": {"min_inclusive": 32, "max_inclusive": 32}, "min_format": 32, "max_format": 32}]}}


class MergeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        merge.ROOT = Path(self.tmp.name)

    def part(self, name, files, meta=META):
        root = Path(self.tmp.name) / "parts" / name
        for path, blob in {"pack.mcmeta": json.dumps(meta), "pack.png": "icon-" + name, **files}.items():
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(blob)

    def config(self, parts):
        return {"name": "All", "description": "gộp", "icon": parts[0], "parts": parts}

    def test_merges_namespaces_shared_files_and_icon(self):
        self.part("A", {"assets/a/f.json": "{}", "shine_a/s.fsh": "same", "assets/minecraft/lang/vi.json": '{"k": "1"}'})
        self.part("B", {"assets/b/f.json": "{}", "shine_a/s.fsh": "same", "assets/minecraft/lang/vi.json": '{"j": "2"}'})
        files = merge.merged_files(self.config(["A", "B"]))
        self.assertEqual({"assets/a/f.json", "assets/b/f.json", "shine_a/s.fsh", "assets/minecraft/lang/vi.json", "pack.mcmeta", "pack.png"}, set(files))
        self.assertEqual({"k": "1", "j": "2"}, json.loads(files["assets/minecraft/lang/vi.json"]))
        self.assertEqual(b"icon-A", files["pack.png"])
        meta = json.loads(files["pack.mcmeta"])
        self.assertEqual("gộp", meta["pack"]["description"])
        self.assertEqual(1, len(meta["overlays"]["entries"]))

    def test_rejects_conflicting_file(self):
        self.part("A", {"shine_a/s.fsh": "one"})
        self.part("B", {"shine_a/s.fsh": "two"})
        with self.assertRaisesRegex(SystemExit, "xung đột"):
            merge.merged_files(self.config(["A", "B"]))

    def test_rejects_conflicting_lang_value_and_formats(self):
        self.part("A", {"assets/minecraft/lang/vi.json": '{"k": "1"}'})
        self.part("B", {"assets/minecraft/lang/vi.json": '{"k": "2"}'})
        with self.assertRaisesRegex(SystemExit, "khoá 'k'"):
            merge.merged_files(self.config(["A", "B"]))
        other = json.loads(json.dumps(META))
        other["pack"]["pack_format"] = 34
        self.part("B", {}, other)
        with self.assertRaisesRegex(SystemExit, "pack_format"):
            merge.merged_files(self.config(["A", "B"]))

    def test_check_detects_stale_or_stray_output(self):
        self.part("A", {"assets/a/f.json": "{}"})
        cfg = self.config(["A"])
        merge.write_tree(merge.merged_files(cfg), Path(self.tmp.name) / "packs" / "All")
        self.assertEqual([], merge.check(cfg))
        (Path(self.tmp.name) / "packs/All/assets/a/f.json").write_text("changed")
        (Path(self.tmp.name) / "packs/All/stray.txt").write_text("x")
        self.assertEqual(2, len(merge.check(cfg)))


if __name__ == "__main__":
    unittest.main()
