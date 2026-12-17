from datetime import datetime
from decimal import Decimal

from sqlalchemy import DECIMAL, CheckConstraint, DateTime, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from src.backend.models.Base import Base


class OfferCache(Base):
    __tablename__ = "offer_cache"
    __table_args__ = (
        CheckConstraint("price >= 0", name="ck_offer_cache_price_non_negative"),
        CheckConstraint(
            "currency IN ('RUB', 'USD', 'EUR')", name="ck_offer_cache_currency"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    service_name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    plan_conditions: Mapped[dict] = mapped_column(JSONB, nullable=False)
    price: Mapped[Decimal] = mapped_column(DECIMAL(19, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    official_url: Mapped[str] = mapped_column(String(500), nullable=False)
    fetched_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, index=True
    )
