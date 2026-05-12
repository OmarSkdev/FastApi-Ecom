from typing import List, Optional
from sqlmodel import SQLModel

class CategoriaBase(SQLModel):
    pass 

class CrearCategoria(CategoriaBase):
    pass 

class ListarCategoria(CategoriaBase):
    pass

class BaseUsuario(SQLModel):
    pass 

class BaseRevision(SQLModel):
    pass 

class ListarRevision(BaseRevision):
    pass 



class ProductoBase(SQLModel):
    nombre: str
    descripcion: str
    precio: float

class CrearProducto(ProductoBase):
    categoria_id: int

class ListarProducto(ProductoBase):
    id: int
    categoria: ListarCategoria
    revision: List[ListarRevision] = []
