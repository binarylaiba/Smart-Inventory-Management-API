from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(min_length=2)
    category: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    minimum_stock: int = Field(default=5, ge=0)


class ProductUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    price: float | None = Field(default=None, gt=0)
    quantity: int | None = Field(default=None, ge=0)
    minimum_stock: int | None = Field(default=None, ge=0)