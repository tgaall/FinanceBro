from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from src.backend.schemas.enums import Currency, PaymentResult


class PaymentConfirmRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    amount: Decimal = Field(ge=0, max_digits=19, decimal_places=4)
    update_regular_price: bool = False


class PaymentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    subscription_id: int
    planned_date: datetime
    confirmed_at: datetime | None
    amount: Decimal
    currency: Currency
    result: PaymentResult
    created_at: datetime
    updated_at: datetime
