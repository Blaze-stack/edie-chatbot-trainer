import tempfile
import unittest
from pathlib import Path

from trainer import build_dataset, clean_line


class TrainerTests(unittest.TestCase):
    def test_clean_line_redacts_common_sensitive_values(self):
        line = clean_line("email me at test@example.com or call 555-123-4567")
        self.assertNotIn("test@example.com", line)
        self.assertNotIn("555-123-4567", line)

    def test_build_dataset_deduplicates(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "messages.txt"
            path.write_text("hello\nhello\nworld\n", encoding="utf-8")
            self.assertEqual(build_dataset([path]), {"speechPatterns": ["hello", "world"]})


if __name__ == "__main__":
    unittest.main()
