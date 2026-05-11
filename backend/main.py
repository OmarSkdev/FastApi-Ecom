from pydantic import BaseModel, Field, create_model
from typing import Annotated, Dict, Type, Any, List, Literal
from fastapi import FastAPI, Depends, Header, Path, HTTPException, status
from datetime import date

app = FastAPI()

# en una APP REAL , esto llega de tu BD
CATEGORIA_DEFINICIONES = {
    1: {"nombre": "laptop",
        "fields": {"tipo_cpu": (str, ...), "ram_gb": (int, ...)}},
    2: {"nombre": "T-Shirt",
        "fields": {"color": (str, ...), "talla": (Literal["S","M","L","XL"], ...)}},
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

PRODUCTO_DATABASE = {
    101: {"categoria_id": 1, "sku": "DELL-XPS-15", "precio": 1899.99, "atributos": {"tipo_cpu": "Intel i9", "ram_gb": 32}},
    202: {"categoria_id": 2, "sku": "PLAIN-WHITE-T", "precio": 15.50, "atributos": {"color": "Blanco", "tamaño": "L"}},
    303: {"categoria_id": 3, "sku": "CNC-MILL-01", "precio": 75000.00, "atributos": {"voltaje": 220, "warranty_expira_en": "2027-12-31"}}
}

@app.get("/productos/{producto_id}")
async def get_producto(producto_id):
    data_producto = PRODUCTO_DATABASE[int(producto_id)]
    if not data_producto:
        raise HTTPException(status_code=404, detail="Producto no existe")
    categoria_id = data_producto["categoria_id"]
    ResponseModel = get_modelo_producto_para_categoria(categoria_id)
    response_data = {
        "sku": data_producto["sku"],
        "precio": data_producto["precio"],
        **data_producto["atributos"]
    }
    try:
        return ResponseModel(**response_data)
    except Exception as error:
        raise HTTPException(status_code=422, detail=f"{error}")
    
@app.get("/productos", response_model=List[Dict[str, Any]])
async def get_todos_productos():
    return list(PRODUCTO_DATABASE.values())










