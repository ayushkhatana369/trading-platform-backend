from pydantic import BaseModel, Field
from typing import Literal


class PaperOrderCreate(BaseModel):
    symbol: str = Field(..., min_length=1)
    side: Literal["BUY", "SELL"]
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)


class PaperOrderOut(BaseModel):
    id: int
    symbol: str
    side: str
    quantity: int
    price: float

    class Config:
        from_attributes = True
