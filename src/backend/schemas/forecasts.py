from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel

from src.backend.schemas.enums import Currency
from src.backend.schemas.service import ExchangeRateRead


class ForecastRead(BaseModel):
    currency: Currency
    monthly_total: Decimal
    yearly_total: Decimal
    rates: list[ExchangeRateRead]


class UpcomingPaymentRead(BaseModel):
    payment_id: int
    subscription_id: int
    subscription_name: str
    planned_date: datetime
    amount: Decimal
    currency: Currency


class DashboardRead(BaseModel):
    forecast: ForecastRead
    upcoming_payments: list[UpcomingPaymentRead]
