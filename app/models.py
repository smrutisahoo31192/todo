from sqlalchemy import Boolean, Column, DateTime, Integer, String, func
from sqlalchemy.orm import declarative_base

from app.colors import DEFAULT_COLOR_CODE

Base = declarative_base()


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    completed = Column(Boolean, default=False)
    color_code = Column(
        String(7),
        nullable=False,
        default=DEFAULT_COLOR_CODE,
        server_default=DEFAULT_COLOR_CODE,
    )
    created_at = Column(DateTime(timezone=False), server_default=func.now())
