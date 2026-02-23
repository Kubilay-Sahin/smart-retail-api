from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from datetime import datetime
from database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    # YENİ EKLENEN SİHİRLİ SATIR: Bu ürün, users tablosundaki hangi id'ye ait?
    # ondelete="CASCADE" demek: Eğer kullanıcı silinirse, onun eklediği ürünler de silinsin demek.

    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)