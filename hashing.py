from passlib.context import CryptContext

# Bcrypt algoritmasını kullanacağımızı belirtiyoruz
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class Hash():
    @staticmethod
    def bcrypt(password: str):
        # Şifreyi alır, karmaşık ve geri döndürülemez bir metne çevirir
        return pwd_context.hash(password)

    @staticmethod
    def verify(plain_password, hashed_password):
        # Kullanıcı giriş yaparken, girdiği şifre ile veritabanındaki şifreli metni karşılaştırır
        return pwd_context.verify(plain_password, hashed_password)