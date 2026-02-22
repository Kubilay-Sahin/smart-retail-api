from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import models.product as product_model
import schemas.product_schema as product_schema

# Bu router'ın prefix'i (ön eki) /products olacak
router = APIRouter(prefix="/products", tags=["Products"])

# 1. YENİ ÜRÜN EKLEME (POST)
@router.post("/", response_model=product_schema.ProductResponse)
def create_product(product: product_schema.ProductCreate, db: Session = Depends(get_db)):
    # Pydantic şemasından gelen veriyi SQLAlchemy modeline çeviriyoruz
    new_product = product_model.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# 2. TÜM ÜRÜNLERİ LİSTELEME (GET)
@router.get("/", response_model=list[product_schema.ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(product_model.Product).all()