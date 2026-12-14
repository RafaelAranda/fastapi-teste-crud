from uuid import UUID


class ItemNotFoundError(Exception):
    """Exceção de domínio: não conhece HTTP. O handler no main.py a traduz para 404."""

    def __init__(self, item_id: UUID) -> None:
        self.item_id = item_id
        super().__init__(f"Item {item_id} não encontrado")
