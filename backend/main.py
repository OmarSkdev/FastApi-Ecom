from pydantic import BaseModel, Field, create_model
from typing import Annotated, Dict, Type, Any
from fastapi import FastAPI, Depends, Header, Path, HTTPException, status
from datetime import date

app = FastAPI()

# en una APP REAL , esto llega de tu BD
CATEGORIA_DEFINICIONES = {
    1: {"nombre": "laptop",
        "fields": {"tipo_cpu": (str, ...), "ram_gb": (int, ...)}},
    2: {"nombre": "T-Shirt",
        "fields": {"color": (str, ...), "talla": (str, "M")}},
    3: {"nombre": "Equipo",
        "fields": {"voltaje": (int, 220), "expira_garantia": (date, ...)}}
}


# crear metodo que permita generar un modelo dinámico
def get_modelo_producto_para_categoria(categoria_id: int) -> Type[BaseModel]:
    #Dependencias: Crear MODELO DINAMICO EN PYDANTIC basado en la Categoría
    categoria = CATEGORIA_DEFINICIONES.get(categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail=f"Categoría Producto {categoria_id} no encontrada")
    
    # Campos Base comun en todos los Productos
    base_fields = {
        'sku': (str, ...),
        'precio': (float, Field(..., gt=0))
    }

    # Agregar campos específicos categorias
    todo_fields = {**base_fields, **categoria["fields"]}

    # Uso create_model para construir la clase
    ModeloProducto = create_model(
        f'Modelo{categoria["nombre"]}Dinámico',
        **todo_fields
    )
    return ModeloProducto

# post request
@app.post("/productos/{categoria_id}")
async def crear_producto_dinamico(
        categoria_id: int,
        request_body: Dict[str, Any]
):
    Modelo = get_modelo_producto_para_categoria(categoria_id)
    try:
        validar_producto = Modelo(**request_body)
    except Exception as error:
        raise HTTPException(status_code=422, detail=error)
    return {
        "mensaje": "Producto creado",
        "producto": validar_producto.model_dump()
    }











