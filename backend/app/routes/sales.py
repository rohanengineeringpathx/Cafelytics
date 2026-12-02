from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime

router = APIRouter(prefix="/sales", tags=["Sales"])

sales = []
next_sale_id = 1


class SaleItem(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    unit_price: float


class SaleCreate(BaseModel):
    items: List[SaleItem]
    payment_method: str


@router.post("/")
def create_sale(sale: SaleCreate):
    global next_sale_id

    if not sale.items:
        raise HTTPException(status_code=400, detail="Sale must contain at least one item")

    for item in sale.items:
        if item.quantity <= 0 or item.unit_price < 0:
            raise HTTPException(status_code=400, detail="Invalid quantity or price")

    total = sum(item.quantity * item.unit_price for item in sale.items)

    new_sale = {
        "id": next_sale_id,
        "items": [item.model_dump() for item in sale.items],
        "payment_method": sale.payment_method,
        "total_amount": total,
        "created_at": datetime.now().isoformat()
    }

    sales.append(new_sale)
    next_sale_id += 1

    return {
        "message": "Sale recorded successfully",
        "sale": new_sale
    }


@router.get("/")
def get_sales():
    return sales


@router.get("/summary")
def sales_summary():
    total_revenue = sum(sale["total_amount"] for sale in sales)

    return {
        "total_sales": len(sales),
        "total_revenue": round(total_revenue, 2)
    }


@router.get("/{sale_id}")
def get_sale(sale_id: int):
    for sale in sales:
        if sale["id"] == sale_id:
            return sale

    raise HTTPException(status_code=404, detail="Sale not found")