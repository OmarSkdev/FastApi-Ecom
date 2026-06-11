from typing import List
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from model.models import Producto
from schemas import CrearProducto
from sqlalchemy.orm import selectinload


async def crear_producto(data_producto: CrearProducto, sesion: AsyncSession) -> Producto:
    db_producto = Producto.model_validate(data_producto)
    sesion.add(db_producto)
    await sesion.commit()
    await sesion.refresh(db_producto)
    exec_query = (select(Producto).where(Producto.id == db_producto.id).\
        options(selectinload(Producto.revision)).\
            options(selectinload(Producto.categoria)) 
    )
    egar_load = await sesion.exec(exec_query)
    return egar_load.one()

async def get_todo_productos(sesion: AsyncSession)-> List[Producto]:
    declaracion = select(Producto).options(selectinload(Producto.revision)).\
        options(selectinload(Producto.categoria))
    resultado = await sesion.exec(declaracion)
    return resultado.all()

async def get_producto_por_id(producto_id: int, sesion: AsyncSession)-> Producto | None:
    declaracion = select(Producto).where(Producto.id == producto_id).\
        options(selectinload(Producto.revision)).\
            options(selectinload(Producto.categoria))
    resultado = await sesion.exec(declaracion)
    return resultado.one_or_none()

async def obtener_productos_por_categoria(categoria_id: int, sesion: AsyncSession) -> List[Producto]:
    declaracion = select(Producto).where(Producto.categoria_id == categoria_id).\
        options(selectinload(Producto.revision)).\
            options(selectinload(Producto.categoria))
    resultado = await sesion.exec(declaracion)
    return resultado.all()

async def get_productos_paginados(skip: int, limit: int, sesion: AsyncSession) -> List[Producto]:
    declaracion = select(Producto).options(selectinload(Producto.revision)).\
        options(selectinload(Producto.categoria)).offset(skip).limit(limit)
    resultado = await sesion.exec(declaracion)
    return resultado.all()
