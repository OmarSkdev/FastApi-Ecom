from fastapi import APIRouter, Depends
from model.models import OrdenProducto
from nucleo.db import get_sesion
from tasks import actualizar_estado_orden
from schemas import CrearOrden, RespuestaOrden
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

router = APIRouter()

@router.post("/realizar-pedido/", response_model=RespuestaOrden)
async def realizar_pedido(orden: CrearOrden, db: AsyncSession = Depends(get_sesion)):
    nueva_orden = OrdenProducto(nombre_cliente=orden.nombre_cliente, item=orden.item)
    db.add(nueva_orden)
    await db.commit()
    await db.refresh(nueva_orden)

    actualizar_estado_orden.delay(nueva_orden.id)  # Llama a la tarea Celery para actualizar el estado de la orden

    return nueva_orden

@router.get("/estado-orden/{id_orden}", response_model=RespuestaOrden)
async def obtener_estado_orden(id_orden: int, db: AsyncSession = Depends(get_sesion)):
    resultado = await db.execute(select(OrdenProducto).where(OrdenProducto.id == id_orden))
    orden = resultado.scalar_one_or_none()
    if not orden:
        return {"error": "Orden no encontrada"}
    return orden