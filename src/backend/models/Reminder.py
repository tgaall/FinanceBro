from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.backend.models.Base import Base

if TYPE_CHECKING:
    from src.backend.models.Subscription import Subscription
    from src.backend.models.User import User


class Reminder(Base):
    __tablename__ = "reminders"
    __table_args__ = (
        CheckConstraint("type IN ('payment', 'trial_end')", name="ck_reminders_type"),
        CheckConstraint(
            "status IN ('scheduled', 'sent', 'failed')", name="ck_reminders_status"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    subscription_id: Mapped[int] = mapped_column(
        ForeignKey("subscriptions.id"), index=True
    )
    send_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    type: Mapped[str] = mapped_column(String(20), nullable=False)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="scheduled", server_default="scheduled"
    )
    dedupe_key: Mapped[str] = mapped_column(String(128), unique=True, nullable=False)

    user: Mapped[User] = relationship(back_populates="reminders")
    subscription: Mapped[Subscription] = relationship(back_populates="reminders")
