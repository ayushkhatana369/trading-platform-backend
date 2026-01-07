from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.deps import get_current_user
from app.db.models.user import User
from app.schemas.drawdown import DrawdownOut
from app.services.drawdown import DrawdownService
from app.db.database import get_db
from app.db.models.price import Price
from app.schemas.analytics import ReturnOut
from app.services.analytics import AnalyticsService
from app.schemas.volatility import VolatilityOut
from app.services.volatility import VolatilityService
from app.schemas.sharpe import SharpeOut
from app.services.sharpe import SharpeService
from app.schemas.cagr import CAGRout
from app.services.cagr import CAGRService

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/returns", response_model=dict)
def get_returns(
    symbol: str = Query(..., description="Stock symbol (e.g. AAPL)"),
    period: Optional[int] = Query(None, gt=1, description="Moving average period"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Calculate daily returns and optional moving average for a symbol.
    """

    prices = (
        db.query(Price)
        .filter(Price.symbol == symbol)
        .order_by(Price.date.asc())
        .all()
    )

    results = AnalyticsService.calculate_returns(
        prices=prices,
        period=period
    )

    returns_out = [ReturnOut(**r) for r in results]

    return {
        "symbol": symbol,
        "period": period,
        "count": len(returns_out),
        "returns": returns_out
    }
    



@router.get("/volatility", response_model=dict)
def get_volatility(
    symbol: str = Query(..., description="Stock symbol (e.g. AAPL)"),
    window: Optional[int] = Query(None, gt=1, description="Rolling window size"),
    db: Session = Depends(get_db),
     current_user: User = Depends(get_current_user),
):
    """
    Calculate rolling volatility for a symbol.
    """

    prices = (
        db.query(Price)
        .filter(Price.symbol == symbol)
        .order_by(Price.date.asc())
        .all()
    )

    results = VolatilityService.calculate_volatility(
        prices=prices,
        window=window
    )

    volatility_out = [VolatilityOut(**v) for v in results]

    return {
        "symbol": symbol,
        "window": window,
        "count": len(volatility_out),
        "volatility": volatility_out
    }




@router.get("/sharpe", response_model=dict)
def get_sharpe(
    symbol: str = Query(..., description="Stock symbol (e.g. AAPL)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Calculate daily Sharpe ratio for a symbol.
    """

    prices = (
        db.query(Price)
        .filter(Price.symbol == symbol)
        .order_by(Price.date.asc())
        .all()
    )

    sharpe_value = SharpeService.calculate_sharpe(prices)

    sharpe_out = SharpeOut(sharpe_ratio=sharpe_value)

    return {
        "symbol": symbol,
        "sharpe_ratio": sharpe_out.sharpe_ratio
    }




@router.get("/cagr", response_model=dict)
def get_cagr(
    symbol: str = Query(..., description="Stock symbol (e.g. AAPL)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Calculate CAGR (Compound Annual Growth Rate) for a symbol.
    """

    prices = (
        db.query(Price)
        .filter(Price.symbol == symbol)
        .order_by(Price.date.asc())
        .all()
    )

    cagr_value = CAGRService.calculate_cagr(prices)

    cagr_out = CAGRout(cagr=cagr_value)

    return {
        "symbol": symbol,
        "cagr": cagr_out.cagr
    }




@router.get("/drawdown", response_model=dict)
def get_max_drawdown(
    symbol: str = Query(..., description="Stock symbol (e.g. AAPL)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Calculate maximum drawdown for a symbol.
    """

    prices = (
        db.query(Price)
        .filter(Price.symbol == symbol)
        .order_by(Price.date.asc())
        .all()
    )

    drawdown_value = DrawdownService.calculate_max_drawdown(prices)

    drawdown_out = DrawdownOut(max_drawdown=drawdown_value)

    return {
        "symbol": symbol,
        "max_drawdown": drawdown_out.max_drawdown
    }
