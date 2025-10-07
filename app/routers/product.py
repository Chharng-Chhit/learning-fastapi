from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.core.db import get_session
from typing import Any
from fastapi import APIRouter, Body, Depends, HTTPException, status
from app.schemas.product_schema import ProductCreate
from app.models.model import Product

router = APIRouter(prefix="/product", tags=["product"])

@router.post("/")
async def create(product: ProductCreate, session: Session = Depends(get_session)) -> Any:
    try:
        body = Product(**product.dict())
        session.add(body)
        session.commit()
        session.refresh(body)
        return body
    except:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product type already exists")

@router.get("/")
async def read(session: Session = Depends(get_session)):
    return session.query(Product).all()

@router.get("/{product_id}")
async def read(product_id: int, session: Session = Depends(get_session)):
    return session.query(Product).filter(Product.id == product_id).first()

@router.put("/{product_id}")
async def update(product_id: int, product: ProductCreate, session: Session = Depends(get_session)):
    try:
        body = session.query(Product).filter(Product.id == product_id).first()
        body.name = product.name
        body.description = product.description
        body.barcode = product.barcode
        body.price = product.price
        body.stock = product.stock
        session.commit()
        session.refresh(body)
        return body
    except:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product type not found")

@router.delete("/{product_id}")
async def delete(product_id: int, session: Session = Depends(get_session)):
    # try:
    body = session.query(Product).filter(Product.id == product_id).first()
    session.delete(body)
    session.commit()
    return {"message": "Product type deleted"}
    # except:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product type not found")