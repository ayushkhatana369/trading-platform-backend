from pydantic import BaseModel


class SharpeOut(BaseModel):
    sharpe_ratio: float
