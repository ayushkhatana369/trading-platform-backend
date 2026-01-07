from typing import List, Callable, Dict
from sqlalchemy.orm import Session

from app.db.models.price import Price
from app.db.models.backtest_run import BacktestRun
from app.schemas.backtest_runtime import BacktestRuntimeResult


class BacktestService:
    """
    Service responsible for running trading strategy backtests.
    """

    # -----------------------------
    # STRATEGIES
    # -----------------------------

    @staticmethod
    def moving_average_strategy(
        prices: List[Price],
        window: int,
        transaction_cost: float,
        slippage: float,
    ) -> BacktestRuntimeResult:

        symbol = prices[0].symbol

        if len(prices) <= window:
            return BacktestRuntimeResult(
                total_trades=0,
                winning_trades=0,
                losing_trades=0,
                total_return=0.0,
                per_symbol_return={symbol: 0.0},
            )

        closes = [p.close for p in prices]
        moving_averages = []

        for i in range(len(closes)):
            if i < window:
                moving_averages.append(None)
            else:
                moving_averages.append(
                    sum(closes[i - window:i]) / window
                )

        in_position = False
        entry_price = 0.0

        total_trades = 0
        winning_trades = 0
        losing_trades = 0
        total_return = 0.0

        for i in range(1, len(closes)):
            ma = moving_averages[i]
            prev_ma = moving_averages[i - 1]

            if ma is None or prev_ma is None:
                continue

            price = closes[i]
            prev_price = closes[i - 1]

            if not in_position and prev_price <= prev_ma and price > ma:
                in_position = True
                entry_price = price * (1 + slippage)

            elif in_position and prev_price >= prev_ma and price < ma:
                in_position = False
                exit_price = price * (1 - slippage)

                net_return = ((exit_price - entry_price) / entry_price) - transaction_cost
                total_return += net_return
                total_trades += 1

                if net_return > 0:
                    winning_trades += 1
                else:
                    losing_trades += 1

        return BacktestRuntimeResult(
            total_trades=total_trades,
            winning_trades=winning_trades,
            losing_trades=losing_trades,
            total_return=total_return,
            per_symbol_return={symbol: total_return},
        )

    @staticmethod
    def buy_and_hold_strategy(
        prices: List[Price],
        transaction_cost: float,
        slippage: float,
    ) -> BacktestRuntimeResult:

        symbol = prices[0].symbol

        entry_price = prices[0].close * (1 + slippage)
        exit_price = prices[-1].close * (1 - slippage)

        net_return = ((exit_price - entry_price) / entry_price) - transaction_cost

        return BacktestRuntimeResult(
            total_trades=1,
            winning_trades=1 if net_return > 0 else 0,
            losing_trades=1 if net_return <= 0 else 0,
            total_return=net_return,
            per_symbol_return={symbol: net_return},
        )

    STRATEGIES: Dict[str, Callable] = {
        "moving_average": moving_average_strategy.__func__,
        "buy_and_hold": buy_and_hold_strategy.__func__,
    }

    # -----------------------------
    # VALIDATED ENTRY POINT
    # -----------------------------

    @classmethod
    def run_backtest(
        cls,
        strategy: str,
        prices: List[Price],
        window: int = 20,
        transaction_cost: float = 0.001,
        slippage: float = 0.0005,
    ) -> BacktestRuntimeResult:

        if strategy not in cls.STRATEGIES:
            raise ValueError(
                f"Invalid strategy '{strategy}'. "
                f"Available strategies: {list(cls.STRATEGIES.keys())}"
            )

        if not prices or len(prices) < 2:
            raise ValueError("Not enough price data to run backtest")

        if strategy == "moving_average":
            if window < 2:
                raise ValueError("window must be >= 2")
            if window >= len(prices):
                raise ValueError(
                    f"window ({window}) must be smaller than available data ({len(prices)})"
                )

            return cls.STRATEGIES[strategy](
                prices, window, transaction_cost, slippage
            )

        return cls.STRATEGIES[strategy](
            prices, transaction_cost, slippage
        )

    # -----------------------------
    # DB SAVE
    # -----------------------------

    @staticmethod
    def save_backtest(
        db: Session,
        strategy: str,
        symbols: List[str],
        total_return: float,
        per_symbol_return: Dict,
    ):
        run = BacktestRun(
            strategy=strategy,
            symbols=symbols,
            total_return=total_return,
            per_symbol_return=per_symbol_return,
        )
        db.add(run)
        db.commit()
        db.refresh(run)
        return run
