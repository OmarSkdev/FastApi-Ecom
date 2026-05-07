from pydantic import BaseModel, Field
from typing import Annotated
from fastapi import FastAPI, Body

app = FastAPI()


class Item(BaseModel):
    nombre: str = Field(..., min_length=4)
    descripcion: str | None = None
    precio: float

# @app.post("/item")
# async def crear_item(item: Item):
#     return item
class Oferta(BaseModel):
    oferta: str

@app.post("/item")
async def crear_item(
    item: Item ,
    oferta: Oferta ,
    flores: Annotated[str, Body()]):
    return {"item": item, "oferta": oferta, "flores": flores}





