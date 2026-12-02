from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.database_models import Product as ProductModel
from app.models.database_models import Category

router = APIRouter(prefix="/products", tags=["Products"])


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    category: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)


def format_product(product, category_name):
    return {
        "id": product.product_id,
        "name": product.product_name,
        "category": category_name,
        "price": float(product.selling_price),
        "is_active": bool(product.is_active)
    }


@router.post("/")
def add_product(product: ProductCreate, db: Session = Depends(get_db)):

    category = db.query(Category).filter(
        Category.category_name == product.category
    ).first()

    if not category:
        category = Category(category_name=product.category)
        db.add(category)
        db.flush()

    new_product = ProductModel(
        product_name=product.name,
        category_id=category.category_id,
        selling_price=product.price,
        is_active=True
    )

    try:
        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        return {
            "message": "Product added successfully",
            "product": format_product(new_product, category.category_name)
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to add product"
        )


@router.get("/")
def get_products(db: Session = Depends(get_db)):

    results = (
        db.query(ProductModel, Category.category_name)
        .outerjoin(Category, ProductModel.category_id == Category.category_id)
        .order_by(ProductModel.product_id)
        .all()
    )

    return [
        format_product(product, category_name)
        for product, category_name in results
    ]


@router.get("/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):

    result = (
        db.query(ProductModel, Category.category_name)
        .outerjoin(Category, ProductModel.category_id == Category.category_id)
        .filter(ProductModel.product_id == product_id)
        .first()
    )

    if not result:
        raise HTTPException(status_code=404, detail="Product not found")

    product, category_name = result
    return format_product(product, category_name)


@router.put("/{product_id}")
def update_product(
    product_id: int,
    updated_product: ProductCreate,
    db: Session = Depends(get_db)
):

    product = db.query(ProductModel).filter(
        ProductModel.product_id == product_id
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    category = db.query(Category).filter(
        Category.category_name == updated_product.category
    ).first()

    if not category:
        category = Category(category_name=updated_product.category)
        db.add(category)
        db.flush()

    product.product_name = updated_product.name
    product.category_id = category.category_id
    product.selling_price = updated_product.price

    try:
        db.commit()
        db.refresh(product)

        return {
            "message": "Product updated successfully",
            "product": format_product(product, category.category_name)
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to update product"
        )


@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(ProductModel).filter(
        ProductModel.product_id == product_id
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    try:
        db.delete(product)
        db.commit()

        return {"message": "Product deleted successfully"}

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Product cannot be deleted. It may be linked to existing sales or recipes."
        )