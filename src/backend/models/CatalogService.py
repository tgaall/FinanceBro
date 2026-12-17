from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.backend.models.Base import Base


class CatalogService(Base):
    __tablename__ = "catalog_services"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    icon_url: Mapped[str | None] = mapped_column(
        String(500), nullable=True, default=None
    )
    official_url: Mapped[str] = mapped_column(String(500), nullable=False)
    category: Mapped[str | None] = mapped_column(
        String(50), nullable=True, default=None
    )
    typical_periodicity: Mapped[str | None] = mapped_column(
        String(20), nullable=True, default=None
    )
