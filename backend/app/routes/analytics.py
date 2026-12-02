from fastapi import APIRouter
from app.routes.products import products
from app.routes.sales import sales

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/dashboard")
def dashboard_summary():

    total_revenue = sum(
        sale["total_amount"] for sale in sales
    )

    total_orders = len(sales)

    average_order_value = (
        total_revenue / total_orders if total_orders else 0
    )

    total_products = len(products)

    return {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "average_order_value": round(average_order_value, 2),
        "total_products": total_products
    }


@router.get("/best-selling-products")
def best_selling_products():

    product_sales = {}

    for sale in sales:
        for item in sale["items"]:
            name = item["product_name"]

            if name not in product_sales:
                product_sales[name] = {
                    "quantity_sold": 0,
                    "revenue": 0
                }

            product_sales[name]["quantity_sold"] += item["quantity"]
            product_sales[name]["revenue"] += (
                item["quantity"] * item["unit_price"]
            )

    result = [
        {
            "product_name": name,
            **details
        }
        for name, details in product_sales.items()
    ]

    return sorted(
        result,
        key=lambda x: x["quantity_sold"],
        reverse=True
    )