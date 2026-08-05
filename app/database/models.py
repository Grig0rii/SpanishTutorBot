from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    telegram_id: Mapped[int] = mapped_column(unique=True)

    username: Mapped[str | None]

    first_name: Mapped[str]

    language: Mapped[str] = mapped_column(default="ru")

    level: Mapped[str] = mapped_column(default="A1")

    goal: Mapped[str | None] = mapped_column(
        String(128),
        nullable=True,
    )

    daily_time: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    notifications_enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    notification_time: Mapped[str | None] = mapped_column(
        String(5),
        nullable=True,
    )

    is_registered: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    last_seen: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )