from sqlmodel import select
from typing import List

from sqlalchemy.ext.asyncio.session import AsyncSession

from model.models import Revision
from schemas import CrearRevision 

async def crear_revision(revision_data: CrearRevision, usuario_id: int, sesion: AsyncSession) -> Revision:
    
    revision_data_dict = revision_data.model_dump()
    bd_revision = Revision(**revision_data_dict, usuario_id=usuario_id)
    sesion.add(bd_revision)
    await sesion.commit()
    await sesion.refresh(bd_revision)
    return bd_revision


async def obtener_revision_por_id(revision_id: int, sesion: AsyncSession) -> List[Revision]:
    declaracion = select(Revision).where(Revision.id == revision_id)
    resultado = await sesion.exec(declaracion)
    return resultado.all()