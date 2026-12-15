#!/usr/bin/env python3
"""Tests for validate_artifact.py. Run: python3 -m unittest discover -s scripts -p 'test_*.py'"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_artifact import validate  # noqa: E402

GOOD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Options</title></head><body><main><h1>Three options</h1><p>Body</p></main></body></html>"""


class ValidateArtifact(unittest.TestCase):
    def check(self, html: str, mode: str = "reader", remote: bool = False, placeholders: bool = False) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "page.html"
            path.write_text(html, encoding="utf-8")
            return validate(path, mode, remote, placeholders)

    def test_minimal_reader_passes(self):
        self.assertEqual(self.check(GOOD), [])

    def test_missing_basics_are_reported(self):
        errors = self.check("<html><body><p>x</p></body></html>")
        joined = " ".join(errors)
        for expected in ("doctype", "lang", "charset", "viewport", "title", "<main>", "<h1>"):
            self.assertIn(expected, joined)

    def test_remote_script_needs_flag(self):
        html = GOOD.replace("</body>", '<script src="https://cdn.example.com/x.js"></script></body>')
        self.assertTrue(self.check(html))
        self.assertEqual(self.check(html, remote=True), [])

    def test_editor_needs_export_control(self):
        self.assertIn("editor has no copy/export/download control", self.check(GOOD, mode="editor"))
        html = GOOD.replace("<p>Body</p>", "<button>Copy as JSON</button>")
        self.assertEqual(self.check(html, mode="editor"), [])

    def test_placeholders(self):
        html = GOOD.replace("Body", "{{name}}")
        self.assertIn("unresolved {{...}} template placeholder", self.check(html))
        self.assertEqual(self.check(html.replace("<p>{{name}}</p>", "<p>{{name}}</p><button>Export</button>"), mode="editor", placeholders=True), [])

    def test_duplicate_ids(self):
        html = GOOD.replace("<p>Body</p>", '<p id="a">1</p><p id="a">2</p>')
        self.assertIn("duplicate id values: a", self.check(html))


if __name__ == "__main__":
    unittest.main()
