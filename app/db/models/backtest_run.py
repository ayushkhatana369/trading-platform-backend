from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from datetime import datetime

from app.db.database import Base


class BacktestRun(Base):
    __tablename__ = "backtest_runs"

    id = Column(Integer, primary_key=True, index=True)
    strategy = Column(String, nullable=False)
    symbols = Column(JSON, nullable=False)  # ["AAPL", "MSFT"]
    total_return = Column(Float, nullable=False)
    per_symbol_return = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
