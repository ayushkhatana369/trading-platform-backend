from sqlalchemy.orm import Session
from app.db.models.backtest import Backtest


class BacktestPersistenceService:

    @staticmethod
    def save(
        db: Session,
        strategy: str,
        symbols: list[str],
        total_return: float,
        per_symbol_return: dict,
    ) -> Backtest:
        backtest = Backtest(
            strategy=strategy,
            symbols=symbols,
            total_return=total_return,
            per_symbol_return=per_symbol_return,
        )

        db.add(backtest)
        db.commit()
        db.refresh(backtest)

        return backtest
