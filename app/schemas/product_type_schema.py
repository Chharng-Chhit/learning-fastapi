from sqlmodel import SQLModel
from typing import Optional
from app.models.model import Product

class ProductTypeBase(SQLModel):
    name: str
    description: str
    
class ProductTypeCreate(ProductTypeBase):
    pass

class ProductTypeRead(ProductTypeBase):
    id: int
    products: list[Product] = []
    class Config:
        from_attributes = True
    
def AnimalDelete(SQLModel):
    id: int 