from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query, Response, status

from app.api.deps import ItemServiceDep
from app.schemas.item import ItemCreate, ItemList, ItemRead, ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])

NOT_FOUND = {status.HTTP_404_NOT_FOUND: {"description": "Item não encontrado"}}


# GET (coleção) -> 200
@router.get("", response_model=ItemList, summary="Lista itens (paginado)")
async def list_items(
    service: ItemServiceDep,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> ItemList:
    return service.list_items(skip, limit)


# GET (recurso) -> 200 | 404
@router.get("/{item_id}", response_model=ItemRead, responses=NOT_FOUND, summary="Busca item por id")
async def get_item(item_id: UUID, service: ItemServiceDep) -> ItemRead:
    return service.get_item(item_id)


# POST -> 201 + header Location
@router.post(
    "",
    response_model=ItemRead,
    status_code=status.HTTP_201_CREATED,
    summary="Cria um item",
)
async def create_item(data: ItemCreate, response: Response, service: ItemServiceDep) -> ItemRead:
    item = service.create_item(data)
    response.headers["Location"] = f"/api/v1/items/{item.id}"
    return item


# PUT (substituição completa) -> 200 | 404
@router.put("/{item_id}", response_model=ItemRead, responses=NOT_FOUND, summary="Atualiza um item")
async def update_item(item_id: UUID, data: ItemUpdate, service: ItemServiceDep) -> ItemRead:
    return service.update_item(item_id, data)


# DELETE -> 204 (sem corpo) | 404
@router.delete(
    "/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses=NOT_FOUND,
    summary="Remove um item",
)
async def delete_item(item_id: UUID, service: ItemServiceDep) -> None:
    service.delete_item(item_id)
