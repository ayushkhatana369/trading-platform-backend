from datetime import date
from typing import Optional
from pydantic import BaseModel


class ReturnOut(BaseModel):
    date: date
    daily_return: float
    ma_return: Optional[float] = None
