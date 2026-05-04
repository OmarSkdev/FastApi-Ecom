from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Item(BaseModel):
    nombre: str
    precio: int
    iva: Optional[float] = None

@app.get("/mensaje")
async def root():
    return{"mensaje": "Hola Mundo"}

@app.get("/items/{nombre_item}")
async def get_items(nombre_item: str, compania: str|None = None):
    return{"nombre item": nombre_item, "Compañía": compania}

@app.get("/items")
async def todos_items(skip : int = 0, limit: int = 10):
    dummy_data = [
        {"nombre": "lap1", "precio": 100},
        {"nombre": "lap2", "precio": 200, "iva": 19},
        {"nombre": "lap3", "precio": 300}
    ]
    return dummy_data[skip: skip + limit]