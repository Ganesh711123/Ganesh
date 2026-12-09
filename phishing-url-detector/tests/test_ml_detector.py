import unittest
from ml_detector import normalize_url


class NormalizeUrlTests(unittest.TestCase):
    def test_adds_https_when_scheme_missing(self):
        self.assertEqual(normalize_url("example.com"), "https://example.com")

    def test_preserves_http_scheme(self):
        self.assertEqual(normalize_url("http://example.com"), "http://example.com")

    def test_rejects_empty_input(self):
        with self.assertRaises(ValueError):
            normalize_url("")

    def test_rejects_text_without_host(self):
        with self.assertRaises(ValueError):
            normalize_url("https://")


if __name__ == "__main__":
    unittest.main()
