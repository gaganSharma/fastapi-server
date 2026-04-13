from typing import List, Optional
from app.repositories.item_repo import item_repo
from app.schemas.item import Item, ItemCreate

class ItemService:
    def get_items(self) -> List[Item]:
        return item_repo.get_all()

    def get_item(self, item_id: int) -> Optional[Item]:
        return item_repo.get_by_id(item_id)

    def create_item(self, item_in: ItemCreate) -> Item:
        # Business logic can be added here (e.g., validation, notifications)
        return item_repo.create(item_in)

item_service = ItemService()
