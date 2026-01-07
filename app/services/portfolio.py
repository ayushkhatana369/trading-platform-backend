from typing import List, Dict
from sqlalchemy.orm import Session

from app.db.models.price import Price
from app.services.backtest import BacktestService


class PortfolioService:
    """
    Service responsible for portfolio-level backtesting.
    """

    @staticmethod
    def backtest_portfolio(
        db: Session,
        symbols: List[str],
        strategy: str,
        window: int = 20,
        transaction_cost: float = 0.001,
        slippage: float = 0.0005,
    ) -> Dict:

        if not symbols:
            raise ValueError("symbols list cannot be empty")

        symbols = list(set(symbols))  # remove duplicates

        per_symbol_return: Dict[str, float] = {}
        total_return = 0.0
        valid_symbols = 0

        for symbol in symbols:
            prices = (
                db.query(Price)
                .filter(Price.symbol == symbol)
                .order_by(Price.date.asc())
                .all()
            )

            if not prices:
                per_symbol_return[symbol] = 0.0
                continue

            try:
                result = BacktestService.run_backtest(
                    strategy=strategy,
                    prices=prices,
                    window=window,
                    transaction_cost=transaction_cost,
                    slippage=slippage,
                )
                per_symbol_return[symbol] = result.total_return
                total_return += result.total_return
                valid_symbols += 1

            except ValueError:
                per_symbol_return[symbol] = 0.0

        if valid_symbols > 0:
            total_return /= valid_symbols
        else:
            total_return = 0.0

        return {
            "symbols": symbols,
            "strategy": strategy,
            "total_return": total_return,
            "per_symbol_return": per_symbol_return,
        }
