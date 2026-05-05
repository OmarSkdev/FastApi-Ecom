from pydantic import BaseModel, validate_call, ValidationError, StringConstraints
from typing import Annotated


""" class Item(BaseModel):
    nombre: str
    precio: int
    iva: Optional[float] = None """

@validate_call
def validar_nombre(nombre: Annotated[str, StringConstraints(min_length=5)]):
    return nombre

try:
    nombre = validar_nombre("Omar")
    print("nombre es válido")

except ValidationError as error:
    print(f"nombre es inválido {error}")
