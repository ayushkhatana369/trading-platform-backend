from typing import List, Optional
import math

from app.db.models.price import Price


class VolatilityService:
    """
    Service responsible for volatility calculations.
    """

    @staticmethod
    def calculate_volatility(
        prices: List[Price],
        window: Optional[int] = None
    ) -> List[dict]:
        """
        Calculate rolling volatility based on daily returns.

        :param prices: List of Price ORM objects ordered by date
        :param window: Rolling window size (optional)
        """

        results = []

        if len(prices) < 2:
            return results

        # Step 1: calculate daily returns
        returns = []
        for i in range(1, len(prices)):
            prev_close = prices[i - 1].close
            curr_close = prices[i].close
            daily_return = (curr_close - prev_close) / prev_close
            returns.append(daily_return)

        # Step 2: calculate rolling volatility (std dev)
        for i in range(len(returns)):
            if window and i + 1 < window:
                continue

            window_returns = (
                returns[i + 1 - window : i + 1]
                if window
                else returns[: i + 1]
            )

            mean = sum(window_returns) / len(window_returns)
            variance = sum(
                (r - mean) ** 2 for r in window_returns
            ) / len(window_returns)

            volatility = math.sqrt(variance)

            results.append({
                "date": prices[i + 1].date,
                "volatility": volatility
            })

        return results
