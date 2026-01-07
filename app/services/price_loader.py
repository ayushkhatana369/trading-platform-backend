from datetime import date

from sqlalchemy.orm import Session

from app.db.models.price import Price
from app.services.market_data import MarketDataService


class PriceLoader:
    """
    Loads market price data into the database.
    """

    @staticmethod
    def load_daily_prices(
        db: Session,
        symbol: str,
        start_date: date,
        end_date: date
    ) -> int:
        """
        Fetch daily prices and store them in the database.
        Returns number of records inserted.
        """

        # ✅ data is defined INSIDE the function
        data = MarketDataService.fetch_daily_prices(
            symbol=symbol,
            start_date=start_date,
            end_date=end_date
        )

        inserted_count = 0

        # ✅ LOOP MUST BE INSIDE THE FUNCTION
        for _, row in data.iterrows():
            price_date = row["date"]

            exists = (
                db.query(Price)
                .filter(
                    Price.symbol == symbol,
                    Price.date == price_date
                )
                .first()
            )

            if exists:
                continue

            price = Price(
                symbol=symbol,
                date=price_date,
                open=float(row["open"]),
                high=float(row["high"]),
                low=float(row["low"]),
                close=float(row["close"]),
                volume=float(row["volume"])
            )

            db.add(price)
            inserted_count += 1

        db.commit()
        return inserted_count
