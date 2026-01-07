from pydantic import BaseModel


class DrawdownOut(BaseModel):
    max_drawdown: float
