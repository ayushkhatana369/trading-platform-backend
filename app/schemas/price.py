from datetime import date
from pydantic import BaseModel


class PriceOut(BaseModel):
    date: date
    open: float
    high: float
    low: float
    close: float
    volume: float

    class Config:
        from_attributes = True
