
import unittest

from app.analyzer import analyze_url


class TestSafeLink(unittest.TestCase):

    def test_https_url(self):
        result = analyze_url("https://google.com")

        self.assertEqual(result["domain"], "google.com")
        self.assertEqual(result["risk_score"], 0)

    def test_ip_address(self):
        result = analyze_url("192.168.1.1/login")

        self.assertEqual(result["domain"], "192.168.1.1")
        self.assertEqual(result["risk_score"], 60)

    def test_suspicious_keyword(self):
        result = analyze_url("http://example.com/login")

        self.assertIn(
            "Сэжигтэй түлхүүр үг: login",
            result["warnings"]
        )


if __name__ == "__main__":
    unittest.main()
