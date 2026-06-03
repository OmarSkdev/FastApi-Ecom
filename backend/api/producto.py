from typing import List, Annotated
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel.ext.asyncio.session import AsyncSession

from nucleo.db import get_sesion
from crud import crud_producto
from schemas import CrearProducto, ListarProducto
from nucleo.auth import obtener_usuario_actual, es_admin
from model.models import Usuario

router = APIRouter()



@router.post("/", status_code=status.HTTP_201_CREATED,
             response_model=ListarProducto,
             dependencies=[Depends(es_admin())])

async def crear_nuevo_producto(
    data_producto: CrearProducto,
    sesion: AsyncSession = Depends(get_sesion),
):
    nuevo_producto = await crud_producto.crear_producto(data_producto=data_producto, sesion=sesion)
    return nuevo_producto

@router.get("/", response_model=List[ListarProducto], dependencies=[Depends(es_admin())])
async def get_todo_producto(
    sesion: AsyncSession = Depends(get_sesion),
    *,
    _: Annotated[Usuario, Depends(obtener_usuario_actual)]
):
    productos = await crud_producto.get_todo_productos(sesion=sesion)
    return productos

@router.get("/paginacion", response_model=List[ListarProducto])
async def get_productos_paginados(
    skip: int = Query(0, ge=0, description="Número de productos a omitir para la paginación"),
    limit: int = Query(10, gt=0, le=100, description="Número máximo de productos a retornar"),
        sesion: AsyncSession = Depends(get_sesion) ):
        productos = await crud_producto.get_productos_paginados(
                    skip=skip, limit=limit, sesion=sesion)
        return productos    
    

@router.get("/{producto_id}", response_model=ListarProducto)
async def get_detalles_producto(
    producto_id: int,
    sesion: AsyncSession = Depends(get_sesion),
    *,
    usuario_admin: Annotated[Usuario, Depends(es_admin())]
):
    producto = await crud_producto.get_producto_por_id(producto_id=producto_id, sesion=sesion)
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Producto con ID{producto_id} no disponible")
    return producto

    