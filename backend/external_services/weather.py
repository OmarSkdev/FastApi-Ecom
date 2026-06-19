from fastapi import Depends
from nucleo.httpx import get_httpx_client
from nucleo.config import get_settings, Settings
import httpx

async def fetch_weather_data(
        nombre_ciudad: str,
        settings: Settings = Depends(get_settings),
        cliente: httpx.AsyncClient = Depends(get_httpx_client)
):
    BaseUrl = "http://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 52.52,
        "longitude": 13.41,
        "current_weather": True,
        "api_key": settings.API_AUTH_KEY
    }

    headers = {
        "User-Agent": "FastAPI-WeatherApp/1.0"
    }

    response = await cliente.get(BaseUrl, params=params, headers=headers, follow_redirects=True)
    response.raise_for_status()

    return response.json()