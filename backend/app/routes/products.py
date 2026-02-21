from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database.database import get_db
from app.database.models import Product, Category
from app.schemas import ProductResponse, ProductDetailResponse

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/all", response_model=List[ProductResponse])
def get_all_products(db: Session = Depends(get_db)):
    """Получить все товары"""
    products = db.query(Product).all()
    return products

@router.get("/get/{id}", response_model=ProductDetailResponse)
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    """Получить товар по ID"""
    product = db.query(Product).filter(Product.id == id).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="Товар не найден")
    
    return product
