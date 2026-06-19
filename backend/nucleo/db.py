from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker
from .config import get_settings



engine = create_async_engine(get_settings().URL_BASEDATOS, echo=True)

AsyncSessionFabrica = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_sesion():
    async with AsyncSessionFabrica() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
