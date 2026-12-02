from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List, Literal, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from decimal import Decimal

from app.database import get_db
from app.models.database_models import Sale, SaleItem, Product, Branch

router = APIRouter(prefix="/sales", tags=["Sales"])


class SaleItemInput(BaseModel):
    product_id: int
    product_name: str
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


class SaleCreate(BaseModel):
    items: List[SaleItemInput]
    payment_method: Literal["cash", "card", "upi"] = "cash"
    branch_id: int = 1
    user_id: Optional[int] = None


def format_sale(sale, items, db):
    formatted_items = []

    for item in items:
        product = db.query(Product).filter(
            Product.product_id == item.product_id
        ).first()

        formatted_items.append({
            "product_id": item.product_id,
            "product_name": product.product_name if product else "Unknown",
            "quantity": item.quantity,
            "unit_price": float(item.unit_price),
            "subtotal": float(item.subtotal)
        })

    return {
        "id": sale.sale_id,
        "items": formatted_items,
        "payment_method": sale.payment_method,
        "total_amount": float(sale.total_amount),
        "created_at": sale.sale_date.isoformat() if sale.sale_date else None,
        "branch_id": sale.branch_id
    }


@router.post("/")
def create_sale(sale: SaleCreate, db: Session = Depends(get_db)):

    if not sale.items:
        raise HTTPException(
            status_code=400,
            detail="Sale must contain at least one item"
        )

    branch = db.query(Branch).filter(
        Branch.branch_id == sale.branch_id
    ).first()

    if not branch:
        raise HTTPException(
            status_code=404,
            detail="Branch not found"
        )

    if sale.user_id is not None:
        from app.models.database_models import User

        user = db.query(User).filter(
            User.user_id == sale.user_id
        ).first()

        if not user:
            raise HTTPException(status_code=404, detail="User not found")

    try:
        total = Decimal("0.00")
        prepared_items = []

        for item in sale.items:
            product = db.query(Product).filter(
                Product.product_id == item.product_id,
                Product.is_active == True
            ).first()

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Active product not found: {item.product_id}"
                )

            # Use the product's actual database price.
            unit_price = Decimal(str(product.selling_price))
            subtotal = unit_price * item.quantity
            total += subtotal

            prepared_items.append({
                "product_id": product.product_id,
                "quantity": item.quantity,
                "unit_price": unit_price,
                "subtotal": subtotal
            })

        new_sale = Sale(
            branch_id=sale.branch_id,
            user_id=sale.user_id,
            total_amount=total,
            payment_method=sale.payment_method
        )

        db.add(new_sale)
        db.flush()

        for item in prepared_items:
            db.add(
                SaleItem(
                    sale_id=new_sale.sale_id,
                    product_id=item["product_id"],
                    quantity=item["quantity"],
                    unit_price=item["unit_price"],
                    subtotal=item["subtotal"]
                )
            )

        db.commit()
        db.refresh(new_sale)

        saved_items = db.query(SaleItem).filter(
            SaleItem.sale_id == new_sale.sale_id
        ).all()

        return {
            "message": "Sale recorded successfully",
            "sale": format_sale(new_sale, saved_items, db)
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to record sale"
        )


@router.get("/")
def get_sales(db: Session = Depends(get_db)):

    all_sales = db.query(Sale).order_by(
        Sale.sale_id.desc()
    ).all()

    result = []

    for sale in all_sales:
        items = db.query(SaleItem).filter(
            SaleItem.sale_id == sale.sale_id
        ).all()

        result.append(format_sale(sale, items, db))

    return result


@router.get("/summary")
def sales_summary(db: Session = Depends(get_db)):

    total_sales = db.query(
        func.count(Sale.sale_id)
    ).scalar()

    total_revenue = db.query(
        func.coalesce(func.sum(Sale.total_amount), 0)
    ).scalar()

    return {
        "total_sales": total_sales,
        "total_revenue": round(float(total_revenue), 2)
    }


@router.get("/{sale_id}")
def get_sale(sale_id: int, db: Session = Depends(get_db)):

    sale = db.query(Sale).filter(
        Sale.sale_id == sale_id
    ).first()

    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")

    items = db.query(SaleItem).filter(
        SaleItem.sale_id == sale_id
    ).all()

    return format_sale(sale, items, db)