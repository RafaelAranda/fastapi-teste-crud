"""Repositório em memória.

Trocar por SQLAlchemy/Dapper-like/etc. depende só de manter esta interface:
service e endpoints não precisam mudar.
"""
from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.schemas.item import ItemCreate, ItemRead, ItemUpdate


class ItemRepository:
    def __init__(self) -> None:
        self._store: dict[UUID, ItemRead] = {}

    def list(self, skip: int, limit: int) -> tuple[list[ItemRead], int]:
        items = list(self._store.values())
        return items[skip : skip + limit], len(items)

    def get(self, item_id: UUID) -> ItemRead | None:
        return self._store.get(item_id)

    def create(self, data: ItemCreate) -> ItemRead:
        now = datetime.now(timezone.utc)
        item = ItemRead(id=uuid4(), created_at=now, updated_at=now, **data.model_dump())
        self._store[item.id] = item
        return item

    def update(self, item_id: UUID, data: ItemUpdate) -> ItemRead | None:
        current = self._store.get(item_id)
        if current is None:
            return None
        updated = current.model_copy(
            update={**data.model_dump(), "updated_at": datetime.now(timezone.utc)}
        )
        self._store[item_id] = updated
        return updated

    def delete(self, item_id: UUID) -> bool:
        return self._store.pop(item_id, None) is not None


# Instância única (singleton) só porque é em memória.
_repository = ItemRepository()


def get_item_repository() -> ItemRepository:
    return _repository
