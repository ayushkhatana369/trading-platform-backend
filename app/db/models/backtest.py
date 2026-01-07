from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func

from app.db.database import Base


class Backtest(Base):
    """
    Stores results of backtest runs.
    """

    __tablename__ = "backtests"

    id = Column(Integer, primary_key=True, index=True)

    strategy = Column(String, nullable=False)
    symbols = Column(String, nullable=False)  # comma-separated symbols

    total_return = Column(Float, nullable=False)
    total_trades = Column(Integer, nullable=False)
    winning_trades = Column(Integer, nullable=False)
    losing_trades = Column(Integer, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
