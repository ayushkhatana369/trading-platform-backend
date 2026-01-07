import pandas as pd
import yfinance as yf
from datetime import date


class MarketDataService:
    """
    Service responsible for fetching and preparing market price data.
    """

    @staticmethod
    def fetch_daily_prices(
        symbol: str,
        start_date: date,
        end_date: date
    ) -> pd.DataFrame:
        """
        Fetch daily OHLCV price data for a symbol and normalize it
        for database insertion.
        """

        data = yf.download(
            symbol,
            start=start_date,
            end=end_date,
            progress=False
        )

        if data.empty:
            raise ValueError(f"No market data found for symbol: {symbol}")

        # 🔥 Flatten MultiIndex columns
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        data.reset_index(inplace=True)
        data.rename(columns={data.columns[0]: "date"}, inplace=True)

        data = data.rename(
            columns={
                "Open": "open",
                "High": "high",
                "Low": "low",
                "Close": "close",
                "Volume": "volume"
            }
        )

        data = data[["date", "open", "high", "low", "close", "volume"]]

        data["date"] = pd.to_datetime(
            data["date"],
            errors="coerce"
        ).dt.date

        data = data.dropna(subset=["date"])

        return data

    # =========================================================
    # ✅ ADD THIS METHOD (REQUIRED FOR PAPER TRADING)
    # =========================================================
    @staticmethod
    def get_latest_price(symbol: str) -> float:
        """
        Fetch latest market price for a symbol.
        Used by paper trading & portfolio valuation.
        """
        ticker = yf.Ticker(symbol)
        data = ticker.history(period="1d")

        if data.empty:
            raise ValueError(f"No latest price found for symbol: {symbol}")

        return float(data["Close"].iloc[-1])
