from typing import List, Optional
from sqlmodel import Field, Relationship, SQLModel

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombreusuario: str = Field(index=True, unique=True)
    password: str
    rol: str = "cliente"

    # Esta relación se llama "reviews"
    revision: List["Revision"] = Relationship(back_populates="usuario")

class Categoria(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True, unique=True)

    # This relationship is named "products"
    productos: List["Producto"] = Relationship(back_populates="categoria")

class Producto(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True)
    descripcion: str
    precio: float
    categoria_id: int = Field(foreign_key="categoria.id")
    
    # Corrected: back_populates now points to "products" in the Category model
    categoria: Categoria = Relationship(back_populates="productos")

    # This relationship is named "reviews"
    revision: List["Revision"] = Relationship(back_populates="productos")

class Revision(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    texto: str
    rating : int

    usuario_id: int = Field(foreign_key="usuario.id")
    # Corrected: back_populates now points to "reviews" in the User model
    usuario: Usuario = Relationship(back_populates="revision")

    producto_id: int = Field(foreign_key="producto.id")
    # Corrected: back_populates now points to "reviews" in the Product model
    productos: Producto = Relationship(back_populates="revision")

class OrdenProducto(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre_cliente: str
    item: str
    estado: str = Field(default="Orden Realizada")

