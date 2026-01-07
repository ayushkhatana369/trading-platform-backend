from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models.backtest_run import BacktestRun

router = APIRouter(
    prefix="/backtests",
    tags=["Backtest History"],
)


@router.get("/")
def list_backtests(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db),
):
    """
    List backtest runs with pagination (latest first).
    """
    offset = (page - 1) * limit

    total = db.query(BacktestRun).count()

    runs = (
        db.query(BacktestRun)
        .order_by(BacktestRun.created_at.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "items": runs,
    }


@router.get("/{backtest_id}")
def get_backtest(
    backtest_id: int,
    db: Session = Depends(get_db),
):
    """
    Get a single backtest by ID.
    """
    run = (
        db.query(BacktestRun)
        .filter(BacktestRun.id == backtest_id)
        .first()
    )

    if not run:
        raise HTTPException(
            status_code=404,
            detail="Backtest not found",
        )

    return run
