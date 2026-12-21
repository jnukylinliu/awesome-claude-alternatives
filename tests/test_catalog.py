import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import catalog


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = catalog.load_catalog(catalog.ROOT / "catalog.json")
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "catalog.json"

    def reject(self):
        self.path.write_text(json.dumps(self.data), encoding="utf-8")
        with self.assertRaises(ValueError):
            catalog.load_catalog(self.path)

    def test_duplicate(self):
        self.data["code"].append(self.data["chat"][0])
        self.reject()

    def test_missing_translation(self):
        del self.data["chat"][0]["zh"]
        self.reject()

    def test_illegal_cell(self):
        self.data["api"][0]["en"][1] = "break | table"
        self.reject()

    def test_insecure_source(self):
        self.data["eval"][0]["source"] = "http://example.org"
        self.reject()

    def test_invalid_date(self):
        self.data["local"][0]["checked"] = "2026-02-29"
        self.reject()

    def test_stable_sort_order(self):
        original = catalog.render(self.data, "zh")
        self.data["agents"].reverse()
        self.assertEqual(original, catalog.render(self.data, "zh"))

    def test_broken_anchor(self):
        page = self.path.with_name("README.md")
        page.write_text("# Test\n\n[Link](#missing)", encoding="utf-8")
        with patch.object(catalog, "ROOT", self.path.parent), self.assertRaises(ValueError):
            catalog.validate_docs()

    def test_duplicate_json_field(self):
        with self.assertRaises(ValueError):
            catalog.unique_keys([("en", "first"), ("en", "second")])


if __name__ == "__main__":
    unittest.main()
