from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models.price import Price
from app.schemas.backtest import BacktestOut
from app.schemas.strategy import StrategyType
from app.services.backtest import BacktestService
from app.core.deps import get_current_user
from app.db.models.user import User
import app.core.roles
from app.core.dependencies import trader_only


router = APIRouter(prefix="/backtest", tags=["Backtesting"])


@router.get("/run", dependencies=[Depends(trader_only)])
def run_backtest(
    symbol: str = Query(..., min_length=1),
    strategy: StrategyType = Query(...),
    window: int = Query(20, gt=1),
    transaction_cost: float = Query(0.001, ge=0),
    slippage: float = Query(0.0005, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # -----------------------------
    # 1️⃣ Strategy validation
    # -----------------------------
    allowed_strategies = ("moving_average", "buy_and_hold")

    if strategy.value not in allowed_strategies:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid strategy. Allowed: {allowed_strategies}",
        )

    # -----------------------------
    # 2️⃣ Window validation (only MA)
    # -----------------------------
    if strategy.value == "moving_average" and window < 2:
        raise HTTPException(
            status_code=400,
            detail="window must be >= 2 for moving_average strategy",
        )

    # -----------------------------
    # 3️⃣ Fetch prices
    # -----------------------------
    prices = (
        db.query(Price)
        .filter(Price.symbol == symbol)
        .order_by(Price.date.asc())
        .all()
    )

    if not prices:
        raise HTTPException(
            status_code=400,
            detail=f"No price data found for symbol '{symbol}'",
        )

    # -----------------------------
    # 4️⃣ Run backtest logic
    # -----------------------------
    result = BacktestService.run_backtest(
        strategy=strategy.value,
        prices=prices,
        window=window,
        transaction_cost=transaction_cost,
        slippage=slippage,
    )

    # -----------------------------
    # 5️⃣ Save result to DB
    # -----------------------------
    saved = BacktestService.save_backtest(
        db=db,
        strategy=strategy.value,
        symbols=[symbol],
        total_return=result.total_return,
        per_symbol_return={symbol: result.total_return},
    )

    # -----------------------------
    # 6️⃣ Return DB-backed response
    # -----------------------------
    return saved
