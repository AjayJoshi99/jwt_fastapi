from sqlalchemy.orm import Mapped, mapped_column , relationship
from sqlalchemy import DateTime, func, ForeignKey
from typing import TYPE_CHECKING
import datetime

from app.db.base import Base

if TYPE_CHECKING : 
    from .user import Users

class Tasks(Base) : 
    __tablename__ = "tasks"

    task_id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title : Mapped[str] = mapped_column(nullable=False)
    description : Mapped[str] = mapped_column(nullable=False)
    status : Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, 
        server_default=func.now() 
    )
    user_id : Mapped[int] = mapped_column(ForeignKey("users.user_id"), nullable=False)

    user : Mapped["Users"] = relationship(back_populates = "user_tasks")