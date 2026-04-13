from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.item import Item, ItemCreate
from app.services.item_service import item_service

router = APIRouter()

@router.get("/", response_model=List[Item])
def read_items():
    return item_service.get_items()

@router.post("/", response_model=Item)
def create_item(item_in: ItemCreate):
    return item_service.create_item(item_in)

@router.get("/{item_id}", response_model=Item)
def read_item(item_id: int):
    item = item_service.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
