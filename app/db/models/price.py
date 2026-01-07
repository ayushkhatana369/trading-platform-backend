from sqlalchemy import Column, Integer, String, Float, Date

from app.db.models.base import BaseModel


class Price(BaseModel):
    """
    Stores historical market price data (OHLCV).
    """

    __tablename__ = "prices"

    id = Column(Integer, primary_key=True, index=True)

    symbol = Column(String, index=True, nullable=False)
    date = Column(Date, index=True, nullable=False)

    open = Column(Float, nullable=False)
    high = Column(Float, nullable=False)
    low = Column(Float, nullable=False)
    close = Column(Float, nullable=False)
    volume = Column(Float, nullable=False)
