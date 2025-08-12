from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Url(Base):
    __tablename__ = 'urls'

    id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement='auto', unique=True)
    original_url: Mapped[str] = mapped_column(String())
    short_code: Mapped[str] = mapped_column(String())
    created_at: Mapped[str] = mapped_column(String())
    expires_at: Mapped[str] = mapped_column(String())
    clicks: Mapped[int] = mapped_column(default=0)
