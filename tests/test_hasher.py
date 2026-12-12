import unittest
import tempfile
from pathlib import Path

from src.hasher import calculate_sha256


class TestHasher(unittest.TestCase):

    def test_valid_file_hash(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "test.txt"
            file_path.write_text("GUJJU CYBERX")

            result = calculate_sha256(file_path)

            self.assertIsNotNone(result)
            self.assertEqual(len(result), 64)

    def test_missing_file(self):
        result = calculate_sha256("missing_file.txt")

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
