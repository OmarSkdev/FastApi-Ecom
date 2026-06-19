from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    URL_BASEDATOS: str = "postgresql+asyncpg://postgres:admin@localhost:5432/ecom_fastapi"

    SECRET_KEY: str
    ALGORITHM: str
    API_AUTH_KEY: str
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()



