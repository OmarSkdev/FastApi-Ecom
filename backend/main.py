from pydantic import BaseModel, validate_call, ValidationError
from typing import Annotated


""" class Item(BaseModel):
    nombre: str
    precio: int
    iva: Optional[float] = None """

@validate_call
def validar_nombre(nombre: str):
    return nombre

try:
    nombre = validar_nombre(nombre="Ali4")
    print("nombre es válido")

except ValidationError as error:
    print(f"nombre es inválido {error}")
