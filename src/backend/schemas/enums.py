from enum import StrEnum


class Currency(StrEnum):
    RUB = "RUB"
    USD = "USD"
    EUR = "EUR"


class BillingCycle(StrEnum):
    DAYS = "days"
    MONTHS = "months"
    YEARS = "years"


class SubscriptionStatus(StrEnum):
    ACTIVE = "active"
    TRIAL = "trial"
    ARCHIVED = "archived"


class PaymentResult(StrEnum):
    PENDING = "pending"
    PAID = "paid"
    SKIPPED = "skipped"


class AgentReportStatus(StrEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
