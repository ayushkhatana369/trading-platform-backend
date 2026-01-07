from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.core.deps import get_current_user
from app.db.models.user import User

from app.db.database import get_db
from app.schemas.portfolio import PortfolioBacktestIn, PortfolioBacktestOut
from app.services.portfolio import PortfolioService
from app.schemas.portfolio import PortfolioBacktestIn, PortfolioBacktestOut
import app.core.roles
from app.core.dependencies import trader_only


router = APIRouter(prefix="/backtest", tags=["Portfolio Backtesting"])


@router.post("/portfolio", dependencies=[Depends(trader_only)])
def run_portfolio_backtest(
    payload: PortfolioBacktestIn,
    strategy: str = Query(...),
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
    if strategy not in allowed_strategies:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid strategy '{strategy}'. Allowed: {allowed_strategies}",
        )

    # -----------------------------
    # 2️⃣ Window validation (only for MA)
    # -----------------------------
    if strategy == "moving_average" and window < 2:
        raise HTTPException(
            status_code=400,
            detail="window must be >= 2 for moving_average strategy",
        )

    # -----------------------------
    # 3️⃣ Run portfolio backtest
    # -----------------------------
    result = PortfolioService.backtest_portfolio(
        db=db,
        symbols=payload.symbols,
        strategy=strategy,
        window=window,
        transaction_cost=transaction_cost,
        slippage=slippage,
    )

    # -----------------------------
    # 4️⃣ Save aggregated result to DB
    # -----------------------------
    saved = BacktestService.save_backtest(
        db=db,
        strategy=strategy,
        symbols=payload.symbols,
        total_return=result["total_return"],
        per_symbol_return=result["per_symbol_return"],
    )

    # -----------------------------
    # 5️⃣ Return DB-backed response
    # -----------------------------
    return saved
