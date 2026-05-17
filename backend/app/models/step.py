from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Integer, String, DateTime
from app.db.base import Base
from datetime import datetime

class Step(Base):
    __tablename__ = "step"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tittle: Mapped[str] = mapped_column(String, nullable=False)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)