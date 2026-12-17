from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    DECIMAL,
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.backend.models.Base import Base

if TYPE_CHECKING:
    from src.backend.models.Payment import Payment
    from src.backend.models.Reminder import Reminder
    from src.backend.models.User import User


class Subscription(Base):
    __tablename__ = "subscriptions"
    __table_args__ = (
        CheckConstraint("price >= 0", name="ck_subscriptions_price_non_negative"),
        CheckConstraint(
            "currency IN ('RUB', 'USD', 'EUR')", name="ck_subscriptions_currency"
        ),
        CheckConstraint(
            "billing_cycle IN ('days', 'months', 'years')",
            name="ck_subscriptions_billing_cycle",
        ),
        CheckConstraint(
            "billing_interval > 0", name="ck_subscriptions_billing_interval"
        ),
        CheckConstraint(
            "status IN ('active', 'trial', 'archived')",
            name="ck_subscriptions_status",
        ),
        CheckConstraint(
            "remind_days_before BETWEEN 0 AND 30",
            name="ck_subscriptions_remind_days_before",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    plan: Mapped[str | None] = mapped_column(String(100), nullable=True, default=None)
    price: Mapped[Decimal] = mapped_column(DECIMAL(19, 4), nullable=False)
    currency: Mapped[str] = mapped_column(
        String(3), default="RUB", server_default="RUB"
    )
    billing_cycle: Mapped[str] = mapped_column(String(10), nullable=False)
    billing_interval: Mapped[int] = mapped_column(Integer, nullable=False)
    next_billing_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    trial_ends_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True, default=None
    )
    category: Mapped[str | None] = mapped_column(
        String(50), nullable=True, default=None
    )
    official_url: Mapped[str | None] = mapped_column(
        String(500), nullable=True, default=None
    )
    note: Mapped[str | None] = mapped_column(Text, nullable=True, default=None)
    remind_days_before: Mapped[int | None] = mapped_column(
        Integer, nullable=True, default=None
    )
    reminders_enabled: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True, server_default="true"
    )
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="active", server_default="active"
    )
    version: Mapped[int] = mapped_column(
        Integer, nullable=False, default=1, server_default="1"
    )

    user: Mapped[User] = relationship(back_populates="subscriptions")
    payments: Mapped[list[Payment]] = relationship(back_populates="subscription")
    reminders: Mapped[list[Reminder]] = relationship(back_populates="subscription")
