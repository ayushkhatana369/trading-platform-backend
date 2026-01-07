from typing import List

from app.db.models.price import Price


class DrawdownService:
    """
    Service responsible for maximum drawdown calculation.
    """

    @staticmethod
    def calculate_max_drawdown(prices: List[Price]) -> float:
        """
        Calculate maximum drawdown using closing prices.

        :param prices: List of Price ORM objects ordered by date
        """

        if len(prices) < 2:
            return 0.0

        peak = prices[0].close
        max_drawdown = 0.0

        for price in prices:
            if price.close > peak:
                peak = price.close

            drawdown = (price.close - peak) / peak

            if drawdown < max_drawdown:
                max_drawdown = drawdown

        return max_drawdown
