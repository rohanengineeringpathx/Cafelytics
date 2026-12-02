import csv
import io

from fastapi import APIRouter, UploadFile, File, HTTPException
from app.routes.sales import sales

router = APIRouter(prefix="/upload", tags=["CSV Upload"])


@router.post("/sales-csv")
async def upload_sales_csv(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".csv"):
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

        imported = 0
        errors = []

        for row_number, row in enumerate(reader, start=2):
            try:
                quantity = int(row["quantity"])
                unit_price = float(row["unit_price"])
                product_id = int(row["product_id"])

                if quantity <= 0 or unit_price < 0 or product_id <= 0:
                    raise ValueError("Invalid product ID, quantity or price")

                sale = {
                    "id": len(sales) + 1,
                    "items": [{
                        "product_id": product_id,
                        "product_name": row["product_name"],
                        "quantity": quantity,
                        "unit_price": unit_price
                    }],
                    "payment_method": row["payment_method"],
                    "total_amount": quantity * unit_price
                }

                sales.append(sale)
                imported += 1

            except (ValueError, TypeError, KeyError) as error:
                errors.append({
                    "row": row_number,
                    "error": str(error)
                })

        return {
            "message": "CSV processing completed",
            "imported_records": imported,
            "failed_records": len(errors),
            "errors": errors
        }

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="Please upload a UTF-8 encoded CSV file"
        )