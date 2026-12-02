import csv
import io

from decimal import Decimal, InvalidOperation

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.database_models import Sale, SaleItem, Product, Branch


router = APIRouter(prefix="/upload", tags=["CSV Upload"])


@router.post("/sales-csv")
async def upload_sales_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    try:
        content = await file.read()
        text = content.decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(text))

        required_columns = {
            "product_id",
            "product_name",
            "quantity",
            "unit_price",
            "payment_method"
        }

        if not reader.fieldnames or not required_columns.issubset(
            set(reader.fieldnames)
        ):
            raise HTTPException(
                status_code=400,
                detail="CSV is missing required columns"
            )

        branch = db.query(Branch).filter(
            Branch.branch_id == 1
        ).first()

        if not branch:
            raise HTTPException(
                status_code=400,
                detail="Default branch (ID 1) does not exist"
            )

        imported = 0
        errors = []

        for row_number, row in enumerate(reader, start=2):
            try:
                product_id = int(row["product_id"])
                quantity = int(row["quantity"])
                payment_method = row["payment_method"].strip().lower()

                if product_id <= 0 or quantity <= 0:
                    raise ValueError("Product ID and quantity must be positive")

                if payment_method not in ["cash", "card", "upi"]:
                    raise ValueError(
                        "Payment method must be cash, card or upi"
                    )

                product = db.query(Product).filter(
                    Product.product_id == product_id,
                    Product.is_active == True
                ).first()

                if not product:
                    raise ValueError(
                        f"Active product with ID {product_id} not found"
                    )

                unit_price = Decimal(str(product.selling_price))

                if unit_price < 0:
                    raise ValueError("Invalid product selling price")

                subtotal = unit_price * quantity

                sale = Sale(
                    branch_id=1,
                    user_id=None,
                    total_amount=subtotal,
                    payment_method=payment_method
                )

                db.add(sale)
                db.flush()

                sale_item = SaleItem(
                    sale_id=sale.sale_id,
                    product_id=product_id,
                    quantity=quantity,
                    unit_price=unit_price,
                    subtotal=subtotal
                )

                db.add(sale_item)
                imported += 1

            except (ValueError, TypeError, KeyError, InvalidOperation) as error:
                errors.append({
                    "row": row_number,
                    "error": str(error)
                })

        db.commit()

        return {
            "message": "CSV import completed successfully",
            "imported_records": imported,
            "failed_records": len(errors),
            "errors": errors
        }

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="Please upload a UTF-8 encoded CSV file"
        )

    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"CSV import failed: {str(error)}"
        )

    finally:
        await file.close()