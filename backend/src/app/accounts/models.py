from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import String

from app.extensions import Base


class Account(Base):
    __tablename__ = "account"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    number: Mapped[str | None] = mapped_column(String(256), default=None, unique=True)
    note: Mapped[str | None] = mapped_column(String(256), default=None)

    def __repr__(self) -> str:
        return f"<Account {self.name!r}>"
