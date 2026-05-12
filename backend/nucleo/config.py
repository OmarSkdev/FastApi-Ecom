from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    URL_BASEDATOS: str = "postgresql+asyncpg://postgres:admin@localhost:5432/ecom_fastapi"

    class Config:
        env_file = ".env"

settings = Settings()