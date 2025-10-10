from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.core.db import get_session
from typing import Any
from fastapi import APIRouter, Body, Depends, HTTPException, status
from app.schemas.product_type_schema import ProductTypeCreate
from app.models.model import Category
from app.schemas.product_type_schema import ProductTypeRead

router = APIRouter(prefix="/product-type", tags=["product-type"])

@router.post("/")
async def create(product_type: ProductTypeCreate, session: Session = Depends(get_session)) -> Any:
    try:
        body = Category(**product_type.dict())
        session.add(body)
        session.commit()
        session.refresh(body)
        return body
    except:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product type already exists")

@router.get("/", response_model=list[ProductTypeRead])
async def read(session: Session = Depends(get_session)):
    return session.query(Category).all()

@router.get("/{product_type_id}")
async def read(product_type_id: int, session: Session = Depends(get_session)):
    return session.query(Category).filter(Category.id == product_type_id).first()

@router.put("/{product_type_id}")
async def update(product_type_id: int, product_type: ProductTypeCreate, session: Session = Depends(get_session)):
    try:
        body = session.query(Category).filter(Category.id == product_type_id).first()
        body.name = product_type.name
        body.description = product_type.description
        session.commit()
        session.refresh(body)
        return body
    except:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product type not found")

@router.delete("/{product_type_id}")
async def delete(product_type_id: int, session: Session = Depends(get_session)):
    # try:
    body = session.query(Category).filter(Category.id == product_type_id).first()
    session.delete(body)
    session.commit()
    return {"message": "Product type deleted"}
    # except:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product type not found")