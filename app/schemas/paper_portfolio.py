from pydantic import BaseModel
from typing import List


class PositionSummary(BaseModel):
    symbol: str
    quantity: int
    average_price: float
    market_price: float
    unrealized_pnl: float


class PortfolioSummaryOut(BaseModel):
    cash_balance: float
    total_positions_value: float
    total_unrealized_pnl: float
    total_equity: float
    positions: List[PositionSummary]
