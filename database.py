from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# DİKKAT: Aşağıdaki SENIN_SIFREN yazan yeri silip kendi veritabanı şifreni yaz!
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/ecommerce_db"

# Veritabanı motorunu (engine) başlatıyoruz
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Veritabanı ile konuşacak oturum (session) fabrikamız
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Tablolarımızın miras alacağı temel sınıf
Base = declarative_base()

# Her API isteğinde veritabanı bağlantısı açıp/kapatacak fonksiyon
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()