import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_promotion.serialization import load_json_document, write_json_document, write_markdown


class SerializationTests(unittest.TestCase):
    def test_json_round_trip(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "payload.json"
            payload = {"a": 1, "b": ["x"]}
            write_json_document(payload, path)

            self.assertEqual(load_json_document(path), payload)

    def test_markdown_write(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "note.md"
            write_markdown("# note", path)

            self.assertEqual(path.read_text(encoding="utf-8"), "# note")
