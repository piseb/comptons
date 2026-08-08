from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import String
from app.extensions import Base

from app.categories.constants import (
    NAME_MAX_LENGTH,
    NOTE_MAX_LENGTH,
)


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(
        String(NAME_MAX_LENGTH), nullable=False, unique=True
    )
    note: Mapped[str | None] = mapped_column(String(NOTE_MAX_LENGTH), default=None)

    def __repr__(self) -> str:
        return f"<Category {self.name!r}>"
