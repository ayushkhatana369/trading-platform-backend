from sqlalchemy import Column, DateTime
from sqlalchemy.sql import func

from app.db.database import Base


class TimestampMixin:
    """
    Adds created_at and updated_at columns to tables.
    """

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        onupdate=func.now()
    )


class BaseModel(Base, TimestampMixin):
    """
    Base class for all database models.
    """
    __abstract__ = True
