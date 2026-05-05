from pydantic import BaseModel, validate_call, ValidationError, StringConstraints, Field
from typing import Annotated


class Item(BaseModel):
    nombre: str = Field(..., min_length=5)
    descripcion: str | None = None
    precio: float

# @validate_call
# def validar_nombre(nombre: Annotated[str, StringConstraints(min_length=5)]):
#     return nombre

try:
    nombre = Item(nombre="Omar80", precio= 1.500)
    productoSinPrecio = nombre.model_dump(exclude={'precio'})
    print(productoSinPrecio)

except ValidationError as error:
    print(f"nombre es inválido {error}")
