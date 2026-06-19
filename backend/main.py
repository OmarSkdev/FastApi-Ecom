from fastapi import FastAPI, Request, status
from api import categoria, producto, revision, usuario, weather
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from contextlib import asynccontextmanager
from fastapi_cache.backends.redis import RedisBackend
import redis.asyncio as redis 
from nucleo.config import get_settings
from fastapi_cache import FastAPICache

@asynccontextmanager
async def lifespan(app: FastAPI):
    redis_client = redis.Redis(
        host="localhost",
        port=6379,
        db=0        
    )

    FastAPICache.init(RedisBackend(redis_client), prefix="fastapi-cache")
    yield
    await redis_client.close()

app = FastAPI(
    title="Ecom FastAPI",
    description="API para la gestión de un e-commerce",
    version="1.0.0",
    lifespan=lifespan
)

async def validar_exepcion_handler(request: Request, exc: RequestValidationError):
    error_amigable = []
    for detalle_error in exc.errors():
        donde_ocurrio = "->".join(str(part) for part in detalle_error["loc"])
        que_salio_mal = detalle_error["msg"]
        error_amigable.append(f"Error en {donde_ocurrio}: {que_salio_mal}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detalle": error_amigable},
    )

app.add_exception_handler(RequestValidationError, validar_exepcion_handler)

origins = [

    "http://localhost:8000",    
    "http://localhost:5173",
    
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],    
)


app.include_router(categoria.router, prefix="/api/v1/categorias", tags=["Categorias"])
app.include_router(producto.router, prefix="/api/v1/productos", tags=["Productos"])
app.include_router(revision.router, prefix="/api/v1/revisiones", tags=["Revisiones"])
app.include_router(usuario.router, prefix="/api/v1/usuarios", tags=["Usuarios"])
app.include_router(weather.router, prefix="/api/v1/weather", tags=["Weather"])

