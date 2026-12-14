from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.repositories.item_repository import ItemRepository, get_item_repository


@pytest.fixture
def client() -> TestClient:
    # Repositório novo por teste = testes isolados (graças à injeção de dependência).
    repo = ItemRepository()
    app.dependency_overrides[get_item_repository] = lambda: repo
    yield TestClient(app)
    app.dependency_overrides.clear()


PAYLOAD = {"name": "Teclado", "description": "Mecânico", "price": "299.90"}


def test_crud_flow(client: TestClient) -> None:
    created = client.post("/api/v1/items", json=PAYLOAD)
    assert created.status_code == 201
    item_id = created.json()["id"]
    assert created.headers["Location"].endswith(item_id)

    assert client.get(f"/api/v1/items/{item_id}").status_code == 200
    assert client.get("/api/v1/items").json()["total"] == 1

    updated = client.put(f"/api/v1/items/{item_id}", json={**PAYLOAD, "name": "Mouse"})
    assert updated.status_code == 200
    assert updated.json()["name"] == "Mouse"

    assert client.delete(f"/api/v1/items/{item_id}").status_code == 204
    assert client.get(f"/api/v1/items/{item_id}").status_code == 404


def test_not_found(client: TestClient) -> None:
    assert client.get(f"/api/v1/items/{uuid4()}").status_code == 404


def test_validation_error(client: TestClient) -> None:
    assert client.post("/api/v1/items", json={"name": "", "price": -1}).status_code == 422
