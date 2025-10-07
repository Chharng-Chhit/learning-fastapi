from sqlmodel import SQLModel
from typing import Optional
from app.models.model import Category

class ProductBase(SQLModel):
    name: str
    barcode: str
    price: float
    is_active: bool
    stock: int
    category_id: int
    description: str
    
class ProductCreate(ProductBase):
    pass

class ProductRead(ProductBase):
    id: int
    product_type: Optional["Category"] = None    
    class Config:
        from_attributes = True

# class AnimalBase(SQLModel):
#     name: str
#     category: str
#     placeOfBirth: Optional[int] = None
#     #owner_id: int

# class AnimalCreate(AnimalBase):
#     #pass is used to indicate an empty block
#     pass
# class AnimalRead(AnimalBase):
#     id: int

#     class Config:
#         from_attributes = True
        
# class AnimalUpdate(SQLModel):
#     name: Optional[str] = None
#     category: Optional[str] = None
#     placeOfBirth: Optional[int] = None
#     #owner_id: Optional[int] = None
    
def AnimalDelete(SQLModel):
    id: int 