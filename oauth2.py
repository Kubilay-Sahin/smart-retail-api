from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from token_manager import SECRET_KEY, ALGORITHM

# Sisteme, kullanıcıların bilet almak için "login" kapısına gitmesi gerektiğini söylüyoruz.
# Bu satır, Swagger UI'daki o "Authorize" (Kilit) butonunu canlandıracak sihirli satırdır!
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Bu fonksiyon her kapıda duracak ve gelen kişinin biletini kontrol edecek
def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Biletiniz geçersiz veya süresi dolmuş. Lütfen tekrar giriş yapın.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Adamın verdiği bileti al ve bizim gizli anahtarımızla (SECRET_KEY) açmayı dene
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("user_id")
        
        if user_id is None:
            raise credentials_exception
            
        return user_id # Bilet gerçekse, adamın ID'sini içeri al
        
    except JWTError:
        raise credentials_exception