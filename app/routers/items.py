from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

_items: dict[int, str] = {}
_next_id = 1


class ItemCreate(BaseModel):
    name: str


class ItemResponse(BaseModel):
    id: int
    name: str


@router.get("/", response_model=list[ItemResponse])
def list_items():
    return [{"id": k, "name": v} for k, v in _items.items()]


@router.post("/", response_model=ItemResponse, status_code=201)
def create_item(body: ItemCreate):
    global _next_id
    _items[_next_id] = body.name
    item = {"id": _next_id, "name": body.name}
    _next_id += 1
    return item


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "name": _items[item_id]}


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Item not found")
    del _items[item_id]
