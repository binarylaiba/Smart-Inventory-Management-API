from fastapi import APIRouter, HTTPException

from app.schemas import ProductCreate, ProductUpdate
from app import storage

router = APIRouter(
    prefix ="/products",
    tags=["Products"]
)

@router.post("/")
def create_products(product: ProductCreate):
    global_product_id = storage.next_product_id

    new_product = {
        "id": global_product_id,
        **product.model_dump()

    }

    storage.products.append(new_product)