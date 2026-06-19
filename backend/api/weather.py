from typing import Any
from external_services.weather import fetch_weather_data
from fastapi import APIRouter, Depends
from nucleo.config import Settings, get_settings
from nucleo.httpx import get_httpx_client
import httpx
from fastapi_cache.decorator import cache

router = APIRouter()

@router.get("/{nombre_ciudad}")
@cache(expire=300)  # Cachea la respuesta durante 300 segundos (5 minutos)
async def get_weather_data(
    nombre_ciudad: str,
    settings: Settings = Depends(get_settings),
    client: httpx.AsyncClient = Depends(get_httpx_client)
):
    weather_data = await fetch_weather_data(nombre_ciudad, settings, client)
    return weather_data


    