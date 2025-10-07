from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship
from datetime import datetime


class Animal(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    category: str = Field(index=True)
    placeOfBirth: int = Field(default=0, index=True)
    # hero_id: int = Field(foreign_key="owner.id")
    # Hero: Optional["Hero"] = Relationship(back_populates="animals")
    
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    email: str = Field(index=True, unique=True)
    password: str
    role: str = Field(index=True)
    create_at: datetime = Field(default=datetime.now())
    
class Category(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: str = Field(index=True)
    products: list["Product"] = Relationship(back_populates="category")
    created_at: datetime = Field(default=datetime.now())

class Product(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key= True)
    barcode: str = Field(index=True, unique=True)
    name: str = Field(index=True)
    description: str = Field(index=True)
    price: float
    is_active: bool
    stock: int
    created_at: datetime = Field(default=datetime.now())
    category_id: int = Field(foreign_key="category.id")
    category: Optional["Category"] = Relationship(back_populates="products")


    