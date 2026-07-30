from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import String

from app.accounts.constants import (
    NAME_MAX_LENGTH,
    NUMBER_MAX_LENGTH,
    NOTE_MAX_LENGTH,
)
from app.extensions import Base


class Account(Base):
    __tablename__ = "account"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(
        String(NAME_MAX_LENGTH), nullable=False, unique=True
    )
    number: Mapped[str | None] = mapped_column(
        String(NUMBER_MAX_LENGTH), default=None, unique=True
    )
    note: Mapped[str | None] = mapped_column(
        String(NOTE_MAX_LENGTH), default=None
    )

    def __repr__(self) -> str:
        return f"<Account {self.name!r}>"
