from typing import List, Optional

from app.db.models.price import Price


class AnalyticsService:
    """
    Service responsible for financial analytics calculations.
    """

    @staticmethod
    def calculate_returns(
        prices: List[Price],
        period: Optional[int] = None
    ) -> List[dict]:
        """
        Calculate daily returns and optional moving average of returns.

        :param prices: List of Price ORM objects ordered by date
        :param period: Moving average period (optional)
        """

        results = []

        if len(prices) < 2:
            return results

        returns = []

        # Calculate daily returns
        for i in range(1, len(prices)):
            prev_close = prices[i - 1].close
            curr_close = prices[i].close

            daily_return = (curr_close - prev_close) / prev_close
            returns.append(daily_return)

        # Calculate moving average if period is provided
        for i in range(len(returns)):
            ma_value = None

            if period and i + 1 >= period:
                ma_value = sum(returns[i + 1 - period : i + 1]) / period

            results.append({
                "date": prices[i + 1].date,
                "daily_return": returns[i],
                "ma_return": ma_value
            })

        return results
