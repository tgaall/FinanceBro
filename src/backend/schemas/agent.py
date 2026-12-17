from datetime import datetime
from decimal import Decimal
from typing import Any

from pydantic import AnyUrl, BaseModel, ConfigDict, Field

from src.backend.schemas.enums import AgentReportStatus, BillingCycle, Currency


class AgentReportCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    force_refresh: bool = False


class SourceRead(BaseModel):
    official_url: AnyUrl
    checked_at: datetime


class OfferRead(BaseModel):
    service_name: str
    plan_conditions: dict[str, Any]
    price: Decimal
    currency: Currency
    billing_cycle: BillingCycle
    billing_interval: int = Field(gt=0)
    source: SourceRead


class AlternativeRead(BaseModel):
    subscription_id: int
    offer: OfferRead
    savings: Decimal
    savings_currency: Currency
    limitations: list[str]


class DuplicateGroupRead(BaseModel):
    subscription_ids: list[int]
    reason: str


class ExpensiveSubscriptionRead(BaseModel):
    subscription_id: int
    name: str
    normalized_monthly_price: Decimal
    currency: Currency


class AgentReportResult(BaseModel):
    duplicates: list[DuplicateGroupRead]
    most_expensive: list[ExpensiveSubscriptionRead]
    alternatives: list[AlternativeRead]
    unverified_services: list[str]


class AgentReportRead(BaseModel):
    id: int
    status: AgentReportStatus
    created_at: datetime
    is_stale: bool
    result: AgentReportResult | None
