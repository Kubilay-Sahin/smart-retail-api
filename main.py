from fastapi import FastAPI
from database import engine, Base
import models.user
import models.product
from database import Base
from routers import products, users, auth

# Bu sihirli satır, yazdığımız modelleri okuyup PostgreSQL'de tabloları otomatik oluşturur!
Base.metadata.create_all(bind=engine)

# API Uygulamamızı başlatıyoruz
app = FastAPI(title="AI E-Commerce API", version="1.0.0")

app.include_router(products.router)
app.include_router(users.router)
app.include_router(auth.router)

# Sistemin çalışıp çalışmadığını test etmek için basit bir karşılama rotası
@app.get("/")
def read_root():
    return {"message": "AI E-Ticaret sisteminin kalbi atiyor! Hoş geldin."}