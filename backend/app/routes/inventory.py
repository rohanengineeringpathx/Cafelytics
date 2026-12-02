from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/inventory", tags=["Inventory"])

inventory = []
next_item_id = 1


class InventoryItemCreate(BaseModel):
    name: str
    unit: str
    current_stock: float = Field(ge=0)
    minimum_stock: float = Field(ge=0)


class StockUpdate(BaseModel):
    quantity: float = Field(gt=0)


@router.post("/")
def add_inventory_item(item: InventoryItemCreate):
    global next_item_id

    new_item = {
        "id": next_item_id,
        **item.model_dump()
    }

    inventory.append(new_item)
    next_item_id += 1

    return {
        "message": "Inventory item added successfully",
        "item": new_item
    }


@router.get("/")
def get_inventory():
    return inventory


@router.get("/low-stock")
def get_low_stock_items():
    return [
        item for item in inventory
        if item["current_stock"] <= item["minimum_stock"]
    ]


@router.patch("/{item_id}/stock-in")
def stock_in(item_id: int, update: StockUpdate):
    for item in inventory:
        if item["id"] == item_id:
            item["current_stock"] += update.quantity
            return {
                "message": "Stock updated successfully",
                "item": item
            }

    raise HTTPException(status_code=404, detail="Inventory item not found")


@router.patch("/{item_id}/stock-out")
def stock_out(item_id: int, update: StockUpdate):
    for item in inventory:
        if item["id"] == item_id:
            if update.quantity > item["current_stock"]:
                raise HTTPException(
                    status_code=400,
                    detail="Insufficient stock"
                )

            item["current_stock"] -= update.quantity

            return {
                "message": "Stock updated successfully",
                "item": item
            }

    raise HTTPException(status_code=404, detail="Inventory item not found")