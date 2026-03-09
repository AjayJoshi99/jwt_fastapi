from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Emailstr, List
from typing import TYPE_CHECKING


from app.db.base import Base

if TYPE_CHECKING : 
    from .tasks import Tasks 

class Users(Base):
    __tablename__ = "users"
    user_id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name : Mapped[str] = mapped_column(min_length=2, max_length=20, nullable = False)
    email : Mapped[Emailstr] = mapped_column(nullable=False)
    hash_password : Mapped[str] = mapped_column(nullable=False)
    is_admin : Mapped[bool] = mapped_column(default=False)

    tasks : Mapped[List[Tasks]] = relationship(back_populates="user")