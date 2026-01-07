from pydantic import BaseModel


class CAGRout(BaseModel):
    cagr: float
