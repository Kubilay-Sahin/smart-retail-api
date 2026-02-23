from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy.orm import Session
from database import get_db
import models.product as product_model
import schemas.product_schema as product_schema
import oauth2

# Bu router'ın prefix'i (ön eki) /products olacak
router = APIRouter(prefix="/products", tags=["Products"])

# 1. YENİ ÜRÜN EKLEME (POST)
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=product_schema.ProductResponse)
def create_product(product: product_schema.ProductCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # Pydantic şemasından gelen veriyi SQLAlchemy modeline çeviriyoruz
    # Ürünü oluştururken sahibinin kim olduğunu (owner_id) zorla içine enjekte ediyoruz!
    new_product = product_model.Product(owner_id=current_user, **product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# 2. TÜM ÜRÜNLERİ LİSTELEME (GET)
@router.get("/", response_model=list[product_schema.ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(product_model.Product).all()

# 3. ÜRÜN SİLME (DELETE)
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    
    # 1. Veritabanında bu ID'ye sahip bir ürün var mı diye bul
    urun_sorgusu = db.query(product_model.Product).filter(product_model.Product.id == id)
    urun = urun_sorgusu.first()

    # 2. Eğer böyle bir ürün hiç yoksa 404 fırlat
    if urun == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id} id'li ürün bulunamadı.")

    # 3. YETKİ KONTROLÜ (SİBER GÜVENLİK DUVARI)
    # Ürünün sahibi (owner_id), şu an giriş yapmış adama (current_user) eşit değilse:
    if urun.owner_id != current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Yetki Hatası: Başkasına ait bir ürünü silemezsiniz!")

    # 4. Her şey tamamsa ürünü veritabanından sil ve onayla
    urun_sorgusu.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)

# 4. ÜRÜN GÜNCELLEME (PUT)
@router.put("/{id}", response_model=product_schema.ProductResponse)
def update_product(id: int, updated_product: product_schema.ProductCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    
    # 1. Güncellenecek ürünü bul
    urun_sorgusu = db.query(product_model.Product).filter(product_model.Product.id == id)
    urun = urun_sorgusu.first()

    # 2. Ürün yoksa 404 fırlat
    if urun == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id} id'li ürün bulunamadı.")

    # 3. YETKİ KONTROLÜ (Sadece kendi ürününü güncelleyebilir!)
    if urun.owner_id != current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Yetki Hatası: Başkasına ait bir ürünü güncelleyemezsiniz!")

    # 4. Her şey tamamsa, Pydantic'ten gelen yeni verilerle ürünü güncelle ve kaydet
    urun_sorgusu.update(updated_product.model_dump(), synchronize_session=False)
    db.commit()
    
    # Güncellenmiş halini geri döndür
    return urun_sorgusu.first()