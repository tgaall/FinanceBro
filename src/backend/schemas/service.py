from datetime import datetime
from decimal import Decimal

from pydantic import AnyUrl, BaseModel, ConfigDict

from src.backend.schemas.enums import Currency


class CatalogServiceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    icon_url: AnyUrl | None
    official_url: AnyUrl
    category: str | None
    typical_periodicity: str | None


class ExchangeRateRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    base_currency: Currency
    quote_currency: Currency
    rate: Decimal
    fetched_at: datetime
