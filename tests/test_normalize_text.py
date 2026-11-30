import unittest

from daily_practice.solutions.normalize_text import normalize_text


class NormalizeTextTests(unittest.TestCase):
    def test_collapses_repeated_spaces(self):
        self.assertEqual(normalize_text("  hello   world  "), "hello world")

    def test_normalizes_tabs_and_newlines(self):
        self.assertEqual(normalize_text("one\ttwo\nthree"), "one two three")

    def test_empty_string(self):
        self.assertEqual(normalize_text(""), "")

    def test_whitespace_only(self):
        self.assertEqual(normalize_text("   \t\n"), "")

    def test_preserves_single_spaces(self):
        self.assertEqual(normalize_text("hello world"), "hello world")

    def test_rejects_non_string_input(self):
        with self.assertRaises(TypeError):
            normalize_text(None)


if __name__ == "__main__":
    unittest.main()
