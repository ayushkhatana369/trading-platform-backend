from pydantic import BaseModel


class PaperPositionOut(BaseModel):
    symbol: str
    quantity: int
    average_price: float

    class Config:
        from_attributes = True
