from pydantic import BaseModel, validate_call, ValidationError, StringConstraints, Field
from typing import Annotated
from fastapi import FastAPI

app = FastAPI()


class Item(BaseModel):
    nombre: str = Field(..., min_length=5)
    descripcion: str | None = None
    precio: float

@app.post("/item")
async def crear_item(item: Item):
    return item
