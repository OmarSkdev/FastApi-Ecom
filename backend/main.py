from pydantic import BaseModel, Field
from typing import Annotated
from fastapi import FastAPI, Depends, Header, Path, HTTPException, status

app = FastAPI()


async def get_db_sesion():
    print("DB sesion > start")
    sesion = {"data": {1: {"nombre": "item 1"}, 2: {"nombre": "item 2"} }}
    try:
        yield(sesion)
    finally:
        print("DB sesion < cerrada")

DB_sesion = Annotated[dict, Depends(get_db_sesion)]

async def get_usuario(token: Annotated[str| None, Header()]=None):
    print("Verificando Auth...")
    usuario = {"nombreusuario": "test_usuario"}
    return usuario

CurrentUsuario = Annotated[dict, Depends(get_usuario)]

class CrearItem(BaseModel):
    nombre: str
    precio: float | None = None

@app.post("/item")
async def crear_item(item: CrearItem, db: DB_sesion, usuario: CurrentUsuario):
    print(f"Usuario {usuario['nombreusuario']} creando el item")
    nuevo_id = max(db["data"].keys() or [0] + 1)
    db["data"][nuevo_id] = item.model_dump()
    return {"id": nuevo_id, **item.model_dump()}

@app.get("/item/{item_id}")
async def leer_item(item_id: Annotated[int, Path(ge=1)], db: DB_sesion):
    print("Leer items")
    if item_id not in db["data"]:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no está presente")
    return{"id": item_id, **db["data"][item_id]}







