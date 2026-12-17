import unittest

from stock_day_values import StockDayValues


class TestStockDayValues(unittest.TestCase):
    def setUp(self):
        self.stock = StockDayValues("AAPL", "yahoo")

    def test_default_values_before_load(self):
        self.assertEqual(self.stock.default_values(), (None, None, None, None))

    def test_str_before_load(self):
        self.assertEqual(str(self.stock), "AAPL None (None, None, None, None)")

    def test_repr(self):
        self.assertEqual(repr(self.stock), "Stock(AAPL, yahoo)")


if __name__ == "__main__":
    unittest.main()
