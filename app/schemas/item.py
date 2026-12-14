from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ItemBase(BaseModel):
    name: str = Field(min_length=1, max_length=100, examples=["Teclado mecânico"])
    description: str | None = Field(default=None, max_length=500)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2, examples=["299.90"])


class ItemCreate(ItemBase):
    """Payload do POST."""


class ItemUpdate(ItemBase):
    """Payload do PUT (substituição completa do recurso)."""


class ItemRead(ItemBase):
    """Contrato de saída: nunca expõe a entidade interna diretamente."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime
    updated_at: datetime


class ItemList(BaseModel):
    items: list[ItemRead]
    total: int
    skip: int
    limit: int
