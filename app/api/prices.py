from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import date

from app.db.database import get_db
from app.db.models.price import Price
from app.services.price_loader import PriceLoader
from app.core.dependencies import viewer_readonly



router = APIRouter(prefix="/prices", tags=["Prices"])


# -------------------------
# GET prices (READ)
# -------------------------
@router.get("/", dependencies=[Depends(viewer_readonly)])
def get_prices(
    symbol: str = Query(...),
    start_date: date | None = None,
    end_date: date | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Price).filter(Price.symbol == symbol)

    if start_date:
        query = query.filter(Price.date >= start_date)
    if end_date:
        query = query.filter(Price.date <= end_date)

    prices = query.order_by(Price.date.asc()).all()

    return {
        "symbol": symbol,
        "count": len(prices),
        "prices": prices,
    }


# -------------------------
# POST load prices (WRITE)
# -------------------------
@router.post("/load")
def load_prices(
    symbol: str,
    start_date: date,
    end_date: date,
    db: Session = Depends(get_db),
):
    inserted = PriceLoader.load_daily_prices(
    db=db,
    symbol=symbol,
    start_date=start_date,
    end_date=end_date,
)

    return {
        "symbol": symbol,
        "inserted": inserted,
    }
