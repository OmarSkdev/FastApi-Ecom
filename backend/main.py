from fastapi import FastAPI
from api import categoria, producto, revision, usuario

app = FastAPI()

app.include_router(categoria.router, prefix="/api/v1/categorias", tags=["Categorias"])
app.include_router(producto.router, prefix="/api/v1/productos", tags=["Productos"])
# app.include_router(revision.router, prefix="/api/v1/revisiones", tags=["Revisiones"])
# app.include_router(usuario.router, prefix="/api/v1/usuarios", tags=["Usuarios"])

