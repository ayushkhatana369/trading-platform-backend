from typing import List, Dict
from pydantic import BaseModel, Field


class PortfolioBacktestIn(BaseModel):
    """
    Input payload for portfolio backtesting.
    """
    symbols: List[str] = Field(..., min_items=1)


class PortfolioBacktestOut(BaseModel):
    """
    Output returned after portfolio backtest is saved.
    """
    id: int
    strategy: str
    symbols: List[str]
    total_return: float
    per_symbol_return: Dict[str, float]

    class Config:
        from_attributes = True
