from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.products import router as products_router
from app.routes.sales import router as sales_router
from app.routes.analytics import router as analytics_router
from app.routes.inventory import router as inventory_router
from app.routes.upload import router as upload_router

app = FastAPI(
    title="Cafelytics API",
    description="Sales Forecasting and Inventory Optimization System",
    version="1.0.0"
)

app.include_router(products_router)
app.include_router(sales_router)
app.include_router(analytics_router)
app.include_router(inventory_router)
app.include_router(upload_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Cafelytics Backend",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Cafelytics"
    }