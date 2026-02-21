from pydantic import BaseModel
from typing import Optional

class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryResponse(CategoryBase):
    id: int
    
    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    category_id: int

class ProductResponse(ProductBase):
    id: int
    
    class Config:
        from_attributes = True

class ProductDetailResponse(ProductResponse):
    category: CategoryResponse
    
    class Config:
        from_attributes = True
