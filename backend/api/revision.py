from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession

from nucleo.db import get_sesion
from crud import crud_revision, crud_producto
from schemas import CrearRevision, ListarRevision

router = APIRouter()

class CrearRevisonConUsuario(CrearRevision):
    id_usuario: int

@router.post("/", response_model=ListarRevision, status_code=status.HTTP_201_CREATED)
async def crear_revision(
    revision_data: CrearRevisonConUsuario,
    sesion: AsyncSession = Depends(get_sesion)
):

    # Verificar que el producto exista
    producto = await crud_producto.obtener_por_id(producto_id=revision_data.id_producto, sesion=sesion)
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {revision_data.id_producto} no encontrado."
        )
    
    # Crear la revisión
    nueva_revision = await crud_revision.crear_revision(
        revision_data=revision_data,
        usuario_id=revision_data.id_usuario,
        sesion=sesion
    )
    return nueva_revision

@router.get("/producto/{id_producto}", response_model=List[ListarRevision])
async def listar_revisiones_por_producto(
    id_producto: int,
    sesion: AsyncSession = Depends(get_sesion)
):
    revisiones = await crud_revision.listar_por_producto(id_producto=id_producto, sesion=sesion)
    return revisiones