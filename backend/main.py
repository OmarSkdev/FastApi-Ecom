from pydantic import BaseModel, validate_call, ValidationError, StringConstraints, Field
from typing import Annotated
from fastapi import FastAPI, Body

app = FastAPI()


# class Item(BaseModel):
#     nombre: str = Field(..., min_length=5)
#     descripcion: str | None = None
#     precio: float

# @app.post("/item")
# async def crear_item(item: Item):
#     return item

@app.post("/item")
async def crear_item(
    nombre: str = Body(...),
    descripcion: str = Body(None),
    precio: float = Body(...),
    oferta: float = Body(None),
):
    item = {"nombre": nombre, "precio": precio}

    if (descripcion):
        item["descripcion"] = descripcion
    else:
        print("no hay descripción")

    if(precio):
        item["precio"] = precio
    
    return item

