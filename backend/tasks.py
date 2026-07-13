import time
from sqlmodel import Session, select
from worker import celery_app
from nucleo.db import get_sesion
from model.models import OrdenProducto
from sqlalchemy import create_engine, update
from nucleo.config import settings

engine = create_engine(settings.URL_BASEDATOS_SYNC, echo=True)

ESTADOS = ["Orden Realizada", "En Proceso", "Enviado", "Entregado"]

def get_sync_session():
    """ with Session(engine) as session:
        yield session """
    return Session(engine)

""" @celery_app.task
def actualizar_estado_orden(orden_id: int):
    sesion = next(get_sync_session())
    
    try:
        orden = sesion.exec(select(OrdenProducto)).filter(OrdenProducto.id == orden_id).first()
        if not orden:
            return {"error": f"No se encontró la orden con ID {orden_id}"}

        for estado in ESTADOS:
            time.sleep(10)  # Simula un retraso en el procesamiento
            orden.estado = estado
            sesion.add(orden)
            sesion.commit()
            sesion.refresh(orden)
        
        return {"orden_id": orden_id, "estado_final": orden.estado}
    finally:
        sesion.close()  """

@celery_app.task
def actualizar_estado_orden(orden_id: int):
    # Abrimos la sesión con un contexto seguro (with)
    with get_sync_session() as sesion:
        try:
            # CORRECCIÓN: Estructura correcta de consulta en SQLModel / SQLAlchemy 2.0
            statement = select(OrdenProducto).where(OrdenProducto.id == orden_id)
            orden = sesion.exec(statement).first()
            
            if not orden:
                return {"error": f"No se encontró la orden con ID {orden_id}"}

            for estado in ESTADOS:
                time.sleep(10)  # Simula un retraso en el procesamiento
                orden.estado = estado
                
                sesion.add(orden)  # Asegúrate de agregar la orden a la sesión antes de hacer commit
                sesion.commit()
                sesion.refresh(orden) 
            
            return {"orden_id": orden_id, "estado_final": orden.estado}
            
        except Exception as e:
            sesion.rollback()
            return {"error": f"Error procesando la orden: {str(e)}"}