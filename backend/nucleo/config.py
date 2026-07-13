from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    URL_BASEDATOS: str = "postgresql+asyncpg://postgres:admin@172.17.0.1:5432/ecom_fastapi"
    URL_BASEDATOS_SYNC: str = "postgresql+psycopg2://postgres:admin@172.17.0.1:5432/ecom_fastapi"
    SECRET_KEY: str
    ALGORITHM: str
    API_AUTH_KEY: str
    
    class Config:
        env_file = ".env"


settings = Settings()

@lru_cache()
def get_settings():
    return Settings()


