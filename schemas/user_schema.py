from pydantic import BaseModel

# Kullanıcı kayıt olurken bizden neleri girmesini isteyeceğiz?
class UserCreate(BaseModel):
    name: str
    email: str
    password: str

# Kullanıcıyı veritabanından çekerken neleri GÖSTERECEĞİZ?
# DİKKAT: Şifreyi burada asla döndürmüyoruz! Güvenlik kuralı #1
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True