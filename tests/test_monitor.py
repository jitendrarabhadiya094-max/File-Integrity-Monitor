import unittest
import tempfile
import json
from pathlib import Path

from src.monitor import check_integrity
from src.hasher import calculate_sha256


class TestMonitor(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.baseline_dir = tempfile.TemporaryDirectory()

        self.folder = Path(self.temp_dir.name)
        self.baseline_file = Path(self.baseline_dir.name) / "baseline.json"

        self.test_file = self.folder / "test.txt"
        self.test_file.write_text("Original Content")

        baseline = {
            "test.txt": calculate_sha256(self.test_file)
        }

        with open(self.baseline_file, "w") as file:
            json.dump(baseline, file)

    def tearDown(self):
        self.temp_dir.cleanup()
        self.baseline_dir.cleanup()

    def test_unchanged_file(self):
        result = check_integrity(self.folder, self.baseline_file)
        self.assertEqual(result, [])

    def test_modified_file(self):
        self.test_file.write_text("Modified Content")

        result = check_integrity(self.folder, self.baseline_file)

        self.assertIn(
            {"file": "test.txt", "status": "MODIFIED"},
            result
        )

    def test_deleted_file(self):
        self.test_file.unlink()

        result = check_integrity(self.folder, self.baseline_file)

        self.assertIn(
            {"file": "test.txt", "status": "DELETED"},
            result
        )

    def test_new_file(self):
        new_file = self.folder / "newfile.txt"
        new_file.write_text("New File Content")

        result = check_integrity(self.folder, self.baseline_file)

        self.assertIn(
            {"file": "newfile.txt", "status": "NEW"},
            result
        )


if __name__ == "__main__":
    unittest.main()
