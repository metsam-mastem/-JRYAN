import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas"

class KnowledgeContractTests(unittest.TestCase):
    def test_all_schema_files_are_valid_json(self):
        files = sorted(SCHEMA_DIR.glob("*.schema.json"))
        self.assertGreaterEqual(len(files), 4)
        for path in files:
            with self.subTest(path=path.name):
                data = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(data.get("type"), "object")
                self.assertIn("title", data)
                self.assertIsInstance(data.get("required"), list)

    def test_core_contracts_exist(self):
        expected = {
            "work-unit.schema.json",
            "evidence-record.schema.json",
            "capability-manifest.schema.json",
            "project-dna.schema.json",
        }
        actual = {p.name for p in SCHEMA_DIR.glob("*.schema.json")}
        self.assertTrue(expected.issubset(actual))

if __name__ == "__main__":
    unittest.main()
