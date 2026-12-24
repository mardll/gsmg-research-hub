import tempfile
import unittest
from pathlib import Path

from scripts.check_new_candidates import filter_candidates, read_lines


class CandidateDedupTests(unittest.TestCase):
    def test_exact_matching_preserves_case_and_order(self):
        new, stats = filter_candidates(
            ["Alpha", "alpha", "Beta", "Alpha", ""],
            ["Alpha", "Old"], casefold=False
        )
        self.assertEqual(new, ["alpha", "Beta"])
        self.assertEqual(stats, {
            "input_nonblank": 4, "input_unique": 3,
            "duplicate_input": 1, "already_existing": 1,
            "new_candidates": 2,
        })

    def test_casefold_is_opt_in(self):
        new, stats = filter_candidates(["Alpha", "ALPHA", "Beta"], ["alpha"], True)
        self.assertEqual(new, ["Beta"])
        self.assertEqual(stats["already_existing"], 1)
        self.assertEqual(stats["duplicate_input"], 1)

    def test_unicode_and_whitespace_are_preserved(self):
        new, _ = filter_candidates([" café ", "café", "東京"], ["café"])
        self.assertEqual(new, [" café ", "東京"])

    def test_crlf_is_normalized(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "list.txt"
            path.write_bytes("one\r\ntwo\r\n".encode("utf-8"))
            self.assertEqual(read_lines(path), ["one", "two"])


if __name__ == "__main__":
    unittest.main()
