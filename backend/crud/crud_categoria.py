from model.models import Categoria, Producto
from schemas import CrearCategoria
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import List
from sqlalchemy.orm import selectinload

async def crear_categoria(categoria_data: CrearCategoria, sesion: AsyncSession) -> Categoria:
    bd_categoria = Categoria.model_validate(categoria_data)
    sesion.add(bd_categoria)
    await sesion.commit()
    await sesion.refresh(bd_categoria)
    return bd_categoria

async def obtener_todas_categorias(sesion: AsyncSession) -> List[Categoria]:
    declaracion = select(Categoria)
    resultado = await sesion.exec(declaracion)
    return resultado.all()

async def obtener_categoria_por_id(categoria_id: int, sesion: AsyncSession) -> Categoria | None:
    declaracion = select(Categoria).where(Categoria.id == categoria_id)
    resultado = await sesion.exec(declaracion)
    return resultado.one_or_none()

async def obtener_productos_por_categoria(categoria_id: int, sesion: AsyncSession) -> List[Producto]:
    declaracion = (select(Producto).where(Producto.categoria_id == categoria_id)
    .options(selectinload(Producto.categoria))
    .options(selectinload(Producto.revision))
    )
    resultado = await sesion.exec(declaracion)
    return resultado.all() 

    
    