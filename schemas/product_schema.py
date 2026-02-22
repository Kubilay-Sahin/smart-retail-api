from pydantic import BaseModel
from typing import Optional

# Ortak özellikler
class ProductBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: float
    stock: int = 0

# Ürün oluştururken istenecek veriler
class ProductCreate(ProductBase):
    pass

# Veritabanından kullanıcıya dönerken (id de eklenecek)
class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True