from typing import List
from datetime import date

from app.db.models.price import Price


class CAGRService:
    """
    Service responsible for CAGR (Compound Annual Growth Rate) calculation.
    """

    @staticmethod
    def calculate_cagr(prices: List[Price]) -> float:
        """
        Calculate CAGR based on first and last closing prices.

        :param prices: List of Price ORM objects ordered by date
        """

        if len(prices) < 2:
            return 0.0

        start_price = prices[0].close
        end_price = prices[-1].close

        if start_price <= 0:
            return 0.0

        start_date: date = prices[0].date
        end_date: date = prices[-1].date

        # Number of years between dates
        days = (end_date - start_date).days
        years = days / 365.25

        if years <= 0:
            return 0.0

        cagr = (end_price / start_price) ** (1 / years) - 1
        return cagr
