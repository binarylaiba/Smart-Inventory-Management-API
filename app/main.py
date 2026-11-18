from fastapi import FastAPI
from app.routers import products

from fastapi import FastAPI
from app.routers import products

app = FastAPI(
    title="Inventory Management API",
    description="Backend API for managing business inventory",
    version="1.0.0"
)

app.include_router(products.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Inventory Management API"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }