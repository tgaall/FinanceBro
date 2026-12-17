from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import BaseModel, ConfigDict, Field, field_validator

from src.backend.schemas.enums import Currency


class TelegramAuthRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    init_data: str = Field(min_length=1)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    display_currency: Currency
    timezone: str
    remind_days_before: int
    bot_connected_at: datetime | None


class AuthResponse(BaseModel):
    user: UserRead


class UserSettingsUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    display_currency: Currency | None = None
    timezone: str | None = None
    remind_days_before: int | None = Field(default=None, ge=0, le=30)

    @field_validator("timezone")
    @classmethod
    def validate_timezone(cls, value: str | None) -> str | None:
        if value is None:
            return value
        try:
            ZoneInfo(value)
        except ZoneInfoNotFoundError:
            raise ValueError("Unknown IANA timezone") from None
        return value
