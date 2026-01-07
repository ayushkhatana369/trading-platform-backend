from typing import List
import math

from app.db.models.price import Price


class SharpeService:
    """
    Service responsible for Sharpe ratio calculation.
    """

    @staticmethod
    def calculate_sharpe(prices: List[Price]) -> float:
        """
        Calculate daily Sharpe ratio using closing prices.

        :param prices: List of Price ORM objects ordered by date
        """

        if len(prices) < 2:
            return 0.0

        # Step 1: compute daily returns
        returns = []
        for i in range(1, len(prices)):
            prev_close = prices[i - 1].close
            curr_close = prices[i].close
            daily_return = (curr_close - prev_close) / prev_close
            returns.append(daily_return)

        if not returns:
            return 0.0

        mean_return = sum(returns) / len(returns)

        variance = sum(
            (r - mean_return) ** 2 for r in returns
        ) / len(returns)

        std_dev = math.sqrt(variance)

        if std_dev == 0:
            return 0.0

        sharpe_ratio = mean_return / std_dev
        return sharpe_ratio
