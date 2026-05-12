from typing import List
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from model.models import Producto
from schemas import CrearProducto

async def crear_producto(data_producto: CrearProducto, sesion: AsyncSession) -> Producto:
    db_producto = Producto.model_validate(data_producto)
    sesion.add(db_producto)
    await sesion.commit()
    await sesion.refresh(db_producto)
    return db_producto

async def get_todo_productos(sesion: AsyncSession)-> List[Producto]:
    declaracion = select(Producto)
    resultado = await sesion.exec(declaracion)
    return resultado.all()

async def get_producto_por_id(producto_id: int, sesion: AsyncSession)-> Producto:
    declaracion = select(Producto).where(Producto.id == producto_id)
    resultado = await sesion.exec(declaracion)
    return resultado.one_or_none()
