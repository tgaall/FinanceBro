from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, CheckConstraint, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.backend.models.Base import Base

if TYPE_CHECKING:
    from src.backend.models.Reminder import Reminder
    from src.backend.models.Subscription import Subscription


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint(
            "display_currency IN ('RUB', 'USD', 'EUR')", name="ck_users_currency"
        ),
        CheckConstraint(
            "remind_days_before BETWEEN 0 AND 30", name="ck_users_remind_days_before"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    display_currency: Mapped[str] = mapped_column(
        String(3), default="RUB", server_default="RUB"
    )
    timezone: Mapped[str] = mapped_column(
        String(64), default="UTC", server_default="UTC"
    )
    remind_days_before: Mapped[int] = mapped_column(default=3, server_default="3")
    bot_connected_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True, default=None
    )

    subscriptions: Mapped[list[Subscription]] = relationship(back_populates="user")
    reminders: Mapped[list[Reminder]] = relationship(back_populates="user")
