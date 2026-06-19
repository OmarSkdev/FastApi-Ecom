from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from crud import crud_categoria, crud_producto
from schemas import CrearCategoria, ListarCategoria, ListarProducto
from nucleo.db import get_sesion

from fastapi_cache.decorator import cache
from fastapi_cache import FastAPICache

router = APIRouter()

@router.post("/", response_model=CrearCategoria, status_code=status.HTTP_201_CREATED)
async def crear_nueva_categoria(    
    categoria_data: CrearCategoria, 
    sesion: AsyncSession = Depends(get_sesion)
):
    nueva_categoria = await crud_categoria.crear_categoria(categoria_data=categoria_data, sesion=sesion)
    return nueva_categoria


@router.get("/", response_model=List[ListarCategoria])
@cache(expire=300, namespace="obtener_todas_categorias")  # Cachea la respuesta durante 60 segundos
async def obtener_todas_las_categorias(
    sesion: AsyncSession = Depends(get_sesion)
):
    categorias = await crud_categoria.obtener_todas_categorias(sesion=sesion)
    return categorias

@router.get("/{categoria_id}", response_model=ListarCategoria)
@cache(expire=300, namespace="obtener_detalles_categoria")  # Cachea la respuesta durante 60 segundos
async def obtener_detalles_categoria(
    categoria_id: int,
    sesion: AsyncSession = Depends(get_sesion)
):
    categoria = await crud_categoria.obtener_categoria_por_id(categoria_id=categoria_id, sesion=sesion)
    if not categoria:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")
    return categoria

@router.get("/{categoria_id}/productos", response_model=List[ListarProducto])
async def obtener_productos_por_categoria(
    categoria_id: int,
    sesion: AsyncSession = Depends(get_sesion)
):
    productos = await crud_producto.obtener_productos_por_categoria(categoria_id=categoria_id, sesion=sesion)
    return productos