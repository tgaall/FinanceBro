from decimal import Decimal
from typing import Annotated

from pydantic import (
    AnyUrl,
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
)

from src.backend.schemas.enums import BillingCycle, Currency, SubscriptionStatus

SubscriptionName = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=50)
]
SubscriptionPrice = Annotated[Decimal, Field(ge=0, max_digits=19, decimal_places=4)]


class SubscriptionCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: SubscriptionName
    plan: str | None = Field(default=None, max_length=100)
    price: SubscriptionPrice
    currency: Currency
    billing_cycle: BillingCycle
    billing_interval: int = Field(gt=0)
    next_billing_date: AwareDatetime
    trial_ends_at: AwareDatetime | None = None
    category: str | None = Field(default=None, max_length=50)
    official_url: AnyUrl | None = None
    note: str | None = Field(default=None, max_length=2000)
    remind_days_before: int | None = Field(default=None, ge=0, le=30)
    reminders_enabled: bool = True


class SubscriptionUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: SubscriptionName | None = None
    plan: str | None = Field(default=None, max_length=100)
    price: SubscriptionPrice | None = None
    currency: Currency | None = None
    billing_cycle: BillingCycle | None = None
    billing_interval: int | None = Field(default=None, gt=0)
    next_billing_date: AwareDatetime | None = None
    trial_ends_at: AwareDatetime | None = None
    category: str | None = Field(default=None, max_length=50)
    official_url: AnyUrl | None = None
    note: str | None = Field(default=None, max_length=2000)
    remind_days_before: int | None = Field(default=None, ge=0, le=30)
    reminders_enabled: bool | None = None


class SubscriptionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    plan: str | None
    price: Decimal
    currency: Currency
    billing_cycle: BillingCycle
    billing_interval: int
    next_billing_date: AwareDatetime
    trial_ends_at: AwareDatetime | None
    category: str | None
    official_url: AnyUrl | None
    note: str | None
    remind_days_before: int | None
    reminders_enabled: bool
    status: SubscriptionStatus
    version: int
