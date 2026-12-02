from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc

from app.database import get_db
from app.models.database_models import Sale, SaleItem, Product

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/dashboard")
def dashboard_summary(db: Session = Depends(get_db)):

    total_revenue = db.query(
        func.coalesce(func.sum(Sale.total_amount), 0)
    ).scalar()

    total_orders = db.query(
        func.count(Sale.sale_id)
    ).scalar()

    total_products = db.query(
        func.count(Product.product_id)
    ).scalar()

    average_order_value = (
        float(total_revenue) / total_orders
        if total_orders else 0
    )

    return {
        "total_revenue": round(float(total_revenue), 2),
        "total_orders": total_orders,
        "average_order_value": round(average_order_value, 2),
        "total_products": total_products
    }


@router.get("/best-selling-products")
def best_selling_products(db: Session = Depends(get_db)):

    results = (
        db.query(
            Product.product_name,
            func.sum(SaleItem.quantity).label("quantity_sold"),
            func.sum(SaleItem.subtotal).label("revenue")
        )
        .join(
            SaleItem,
            Product.product_id == SaleItem.product_id
        )
        .group_by(
            Product.product_id,
            Product.product_name
        )
        .order_by(desc("quantity_sold"))
        .all()
    )

    return [
        {
            "product_name": row.product_name,
            "quantity_sold": int(row.quantity_sold),
            "revenue": round(float(row.revenue), 2)
        }
        for row in results
    ]