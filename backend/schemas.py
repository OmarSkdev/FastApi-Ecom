from typing import List, Optional
from sqlmodel import SQLModel

class UsuarioBase(SQLModel):
    nombreusuario: str
    rol: str = "cliente"

class CrearUsuario(UsuarioBase):
    password: str

class ListarUsuario(UsuarioBase):
    id: int


# Categoria
class CategoriaBase(SQLModel):
    nombre: str
    

class CrearCategoria(CategoriaBase):
    pass 

class ListarCategoria(CategoriaBase):
    id: int


# --- REVISION (Pasada arriba para que ListarProducto la reconozca) ---
class RevisionBase(SQLModel):
    texto: str
    calificacion: int

class CrearRevision(RevisionBase):
    producto_id: int

class ListarRevision(RevisionBase):
    id: int
    usuario: ListarUsuario
    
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





class ListarRevision(RevisionBase):
    id: int
    usuario: ListarUsuario
    
    
