from typing import Annotated

from fastapi import Depends

from app.repositories.item_repository import ItemRepository, get_item_repository
from app.services.item_service import ItemService


def get_item_service(
    repo: Annotated[ItemRepository, Depends(get_item_repository)],
) -> ItemService:
    return ItemService(repo)


ItemServiceDep = Annotated[ItemService, Depends(get_item_service)]
