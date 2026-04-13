from typing import List, Optional
from app.schemas.item import Item, ItemCreate

class ItemRepository:
    def __init__(self):
        # In-memory storage for demonstration
        self.items: List[Item] = []
        self._id_counter = 1

    def get_all(self) -> List[Item]:
        return self.items

    def get_by_id(self, item_id: int) -> Optional[Item]:
        for item in self.items:
            if item.id == item_id:
                return item
        return None

    def create(self, item_in: ItemCreate) -> Item:
        new_item = Item(id=self._id_counter, **item_in.dict())
        self.items.append(new_item)
        self._id_counter += 1
        return new_item

# Singleton instance for demo purposes
item_repo = ItemRepository()
