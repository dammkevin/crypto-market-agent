import unittest
from main import format_quote, report, SAMPLE


class ReportTests(unittest.TestCase):
    def test_demo_label(self):
        self.assertIn("Fictional", report(SAMPLE))

    def test_changes(self):
        self.assertIn("+2.00%", format_quote("BTC", SAMPLE["BTC"]))
        self.assertIn("-1.00%", format_quote("ETH", SAMPLE["ETH"]))

    def test_small_price(self):
        self.assertIn("$0.00304500", format_quote("PUMP", SAMPLE["PUMP"]))

    def test_missing_or_invalid(self):
        for pair in (None, (0, 1), (1, None)):
            self.assertIn("Unavailable", format_quote("BTC", pair))
