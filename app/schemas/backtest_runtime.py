from typing import Dict
from pydantic import BaseModel


class BacktestRuntimeResult(BaseModel):
    total_trades: int
    winning_trades: int
    losing_trades: int
    total_return: float
    per_symbol_return: Dict[str, float]
