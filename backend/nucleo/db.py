from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker
from .config import settings


engine = create_async_engine(settings.URL_BASEDATOS, echo=True)

AsyncSessionFabrica = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)
