from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, func
from typing import List
from datetime import datetime

from app.db.base import Base


class LockAccount(Base):
    __tablename__ = "lock_account"

    username : Mapped[str] = mapped_column(primary_key=True,nullable=False)
    failed_attempts : Mapped[int] = mapped_column(nullable=False, default=0)
    timestamp : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now() )
    