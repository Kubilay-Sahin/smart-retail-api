from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models.user as user_model
import schemas.user_schema as user_schema
from hashing import Hash

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=user_schema.UserResponse)
def create_user(user: user_schema.UserCreate, db: Session = Depends(get_db)):
    
    kullanici_var_mi = db.query(user_model.User).filter(user_model.User.email == user.email).first()
    if kullanici_var_mi:
        raise HTTPException(status_code=400, detail="Bu e-posta adresi zaten kayıtlı.")

    yeni_kullanici = user_model.User(
        name=user.name,
        email=user.email,
        password_hash=Hash.bcrypt(user.password)
    )
    
    db.add(yeni_kullanici)
    db.commit()
    db.refresh(yeni_kullanici)
    
    return yeni_kullanici