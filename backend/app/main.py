from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.settings import settings
from app.routes import products
from app.database.migrations import create_tables, seed_data
import os

app = FastAPI(
    title=settings.app_title,
    version=settings.app_version
)

# CORS middleware для работы с фронтендом
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Монтируем папку с изображениями как статические файлы
photo_cards_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "photo_cards")
if os.path.exists(photo_cards_path):
    app.mount("/photo_cards", StaticFiles(directory=photo_cards_path), name="photo_cards")

# Подключение роутов
app.include_router(products.router)

@app.on_event("startup")
def startup_event():
    """Инициализация базы данных при запуске"""
    create_tables()
    seed_data()

@app.get("/")
def root():
    return {"message": "Product Catalog API"}
