from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./products.db"
    app_title: str = "Product Catalog API"
    app_version: str = "1.0.0"

settings = Settings()
