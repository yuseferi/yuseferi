import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import generate
import refresh_projects as refresh


class Response(io.BytesIO):
    def __init__(self, value):
        super().__init__(json.dumps(value).encode())


class RefreshTests(unittest.TestCase):
    def test_repository_metadata_and_rename(self):
        data = {"id": 1, "name": "renamed", "private": False,
                "owner": {"login": "yuseferi"}, "description": 'New "thing" & more',
                "language": "Go"}
        with patch.object(refresh, "urlopen", return_value=Response(data)):
            self.assertEqual(refresh.fetch_project(1), ("renamed", "Go", 'New "thing" & more'))
        data["private"] = True
        with patch.object(refresh, "urlopen", return_value=Response(data)):
            with self.assertRaises(ValueError):
                refresh.fetch_project(1)

    def test_refresh_updates_readme_and_valid_svg(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            readme = root / "README.md"
            readme.write_text("before\n" + refresh.START + "\nold\n" + refresh.END + "\nafter\n")
            with patch.object(refresh, "README", readme), patch.object(refresh, "PROJECT_IDS", (1,)), \
                    patch.object(refresh, "fetch_project", return_value=("renamed", "Go", 'A "quote" & thing')), \
                    patch.object(generate, "CARDS", str(root / "cards")):
                refresh.refresh()
            text = readme.read_text()
            self.assertIn('github.com/yuseferi/renamed', text)
            self.assertIn('&quot;quote&quot; &amp; thing', text)
            self.assertTrue(text.startswith("before\n"))
            self.assertTrue(text.endswith("\nafter\n"))
            for theme in generate.THEMES:
                ET.parse(root / "cards" / f"renamed-{theme}.svg")

    def test_failed_fetch_leaves_files_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            readme = root / "README.md"
            original = refresh.START + "\nold\n" + refresh.END
            readme.write_text(original)
            with patch.object(refresh, "README", readme), patch.object(refresh, "PROJECT_IDS", (1, 2)), \
                    patch.object(refresh, "fetch_project", side_effect=[("name", "Go", "text"), OSError("API down")]), \
                    patch.object(generate, "CARDS", str(root / "cards")):
                with self.assertRaises(OSError):
                    refresh.refresh()
            self.assertEqual(readme.read_text(), original)
            self.assertFalse((root / "cards").exists())


if __name__ == "__main__":
    unittest.main()
