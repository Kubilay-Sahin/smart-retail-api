from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
import models.user as user_model
from hashing import Hash
from token_manager import create_access_token

router = APIRouter(tags=["Authentication"])

@router.post("/login")
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    
    # 1. Kullanıcıyı veritabanında ara (Swagger arayüzü e-postayı 'username' alanına yazar)
    kullanici = db.query(user_model.User).filter(user_model.User.email == user_credentials.username).first()
    
    if not kullanici:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Geçersiz Kimlik Bilgileri")

    # 2. Şifreyi doğrula (Kullanıcının girdiği şifre ile veritabanındaki şifreli metni karşılaştır)
    if not Hash.verify(user_credentials.password, kullanici.password_hash):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Geçersiz Kimlik Bilgileri")

    # 3. Her şey doğruysa Bilet (Token) Üret ve Teslim Et!
    access_token = create_access_token(data={"user_id": kullanici.id})
    
    return {"access_token": access_token, "token_type": "bearer"}