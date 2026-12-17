class StockDayValues:
    def __init__(self, symbol, source):
        self._symbol = symbol
        self._source = source

        self._datum = None
        self._open = None
        self._close = None
        self._high = None
        self._low = None
        self._volume = None

        self._pre_market = []
        self._post_market = []
        self._market = []

    def _connect_provider(self):
        pass

    def _fetch_data(self):
        pass

    def _data_valid(self):
        pass

    def load(self, date):
        self._connect_provider()
        self._fetch_data()
        if self._data_valid() != True
            raise ValueError("invalid data by provider")
        return self

    def default_values(self):
        return self._datum, self._open, self._close, self._volume

    def __str__(self):
        return f"{self.symbol} {self.datum} {self.default_values()}"

    def __repr_(self):
        return f"Stock({self._symbol}, {self._source})"

if __name__ == "__main__":
    import yfinance
    import daterange

    aapl_2026 = []
    for date_value in daterange.date_range("2026/01/01", "2026/12/17"):
        aapl = StockDayValues("AAPL", yfinance)
        try:
            aapl.load(date_value)
            d, o, c, l, h = aapl.default_values()
            aapl_2026.append(aapl)
        except ValueError as e: # Entscheidung  ist aufgabenbezogen!
            print("Error:", e)
            print("added None for this date {date_value}")
            aapl_2026.append(None)
