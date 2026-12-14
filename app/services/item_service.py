from uuid import UUID

from app.core.exceptions import ItemNotFoundError
from app.repositories.item_repository import ItemRepository
from app.schemas.item import ItemCreate, ItemList, ItemRead, ItemUpdate


class ItemService:  

    def __init__(self, repository: ItemRepository) -> None:
        self._repo = repository

    def list_items(self, skip: int, limit: int) -> ItemList:
        items, total = self._repo.list(skip, limit)
        return ItemList(items=items, total=total, skip=skip, limit=limit)

    def get_item(self, item_id: UUID) -> ItemRead:
        item = self._repo.get(item_id)
        if item is None:
            raise ItemNotFoundError(item_id)
        return item

    def create_item(self, data: ItemCreate) -> ItemRead:
        return self._repo.create(data)

    def update_item(self, item_id: UUID, data: ItemUpdate) -> ItemRead:
        item = self._repo.update(item_id, data)
        if item is None:
            raise ItemNotFoundError(item_id)
        return item

    def delete_item(self, item_id: UUID) -> None:
        if not self._repo.delete(item_id):
            raise ItemNotFoundError(item_id)
