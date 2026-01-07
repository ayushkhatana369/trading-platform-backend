from datetime import date
from pydantic import BaseModel


class VolatilityOut(BaseModel):
    date: date
    volatility: float
