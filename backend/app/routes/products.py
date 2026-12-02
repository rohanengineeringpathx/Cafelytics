from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/products", tags=["Products"])

# Temporary in-memory storage
products = []
next_id = 1


class Product(BaseModel):
    name: str
    category: str
    price: float
    description: Optional[str] = None


@router.post("/")
def add_product(product: Product):
    global next_id

    new_product = {
        "id": next_id,
        **product.model_dump()
    }

    products.append(new_product)
    next_id += 1

    return {
        "message": "Product added successfully",
        "product": new_product
    }


@router.get("/")
def get_products():
    return products


@router.get("/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


@router.put("/{product_id}")
def update_product(product_id: int, updated_product: Product):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products[index] = {
                "id": product_id,
                **updated_product.model_dump()
            }
            return products[index]

    raise HTTPException(status_code=404, detail="Product not found")


@router.delete("/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Product deleted successfully"}

    raise HTTPException(status_code=404, detail="Product not found")