from datetime import datetime
from typing import Dict, List
from pydantic import BaseModel


class BacktestOut(BaseModel):
    id: int
    strategy: str
    symbols: List[str]
    total_return: float
    per_symbol_return: Dict[str, float]
    created_at: datetime

    class Config:
        from_attributes = True
