from datetime import datetime, timedelta
from jose import jwt

# Bu bizim imzamız. İleride canlıya alırken bunu çok karmaşık bir şifreyle değiştireceğiz.
SECRET_KEY = "super_gizli_ve_kimsenin_bilmedigi_anahtar" 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30 # Biletin süresi 30 dakika

def create_access_token(data: dict):
    to_encode = data.copy()
    # Şu anki saate 30 dakika ekle (Biletin bitiş süresi)
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    # Veriyi, anahtarı ve algoritmayı karıştırıp kırılmaz bir bilet (token) oluştur
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt