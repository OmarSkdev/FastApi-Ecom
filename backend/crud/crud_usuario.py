from model.models import Usuario
from schemas import CrearUsuario
from sqlmodel.ext.asyncio.session import AsyncSession
from nucleo.seguridad import get_password_hash, verificar_password
from sqlmodel import select


async def crear_usuario(usuario_data: CrearUsuario, sesion: AsyncSession) -> Usuario:
    hashed_password = get_password_hash(usuario_data.password)
    dict_usuario = usuario_data.model_dump(exclude={"password"})
    bd_usuario = Usuario(**dict_usuario, password=hashed_password)

    sesion.add(bd_usuario)
    await sesion.commit()
    await sesion.refresh(bd_usuario)
    return bd_usuario

async def obtener_usuario_por_id(usuario_id: int, sesion: AsyncSession) -> Usuario | None:
    declaracion = select(Usuario).where(Usuario.id == usuario_id)
    resultado = await sesion.exec(declaracion)  
    return resultado.one_or_none()

async def obtener_usuario_por_nombreusuario(nombreusuario: str, sesion: AsyncSession) -> Usuario | None:
    declaracion = select(Usuario).where(Usuario.nombreusuario == nombreusuario)
    resultado = await sesion.exec(declaracion)  
    return resultado.one_or_none()