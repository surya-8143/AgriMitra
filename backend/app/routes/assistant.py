"""
Assistant & Weather Routes - server-side proxies for third-party APIs.

The Gemini and OpenWeather API keys stay on the server; clients call these
authenticated endpoints instead of embedding the keys in the app bundle.
"""
from typing import Any, Dict, Optional

import httpx
from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field

from app.auth.dependencies import get_current_user
from app.config import get_settings
from app.models.user import User
from app.utils.logger import logger


router = APIRouter(prefix="/assistant", tags=["Assistant"])
weather_router = APIRouter(prefix="/weather", tags=["Weather"])

_GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
_OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5"
_TIMEOUT = httpx.Timeout(30.0)


# ── Assistant (Gemini) ────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=4000)
    language: str = Field("English", max_length=32)


class ChatResponse(BaseModel):
    reply: str


@router.post("/chat", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    current_user: User = Depends(get_current_user),
) -> ChatResponse:
    """Send a farmer's message to Gemini and return the reply text."""
    settings = get_settings()
    if not settings.gemini_api_key:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "Assistant is not configured")

    prompt = (
        f"You are a helpful farm assistant. Please reply in {body.language}. "
        "Keep the language simple and easy to understand for a farmer.\n\n"
        f"User: {body.prompt}"
    )
    try:
        async with httpx.AsyncClient(timeout=_TIMEOUT) as client:
            resp = await client.post(
                _GEMINI_URL.format(model=settings.gemini_model),
                headers={"x-goog-api-key": settings.gemini_api_key},
                json={"contents": [{"parts": [{"text": prompt}]}]},
            )
    except httpx.HTTPError as exc:
        logger.warning(f"Gemini request failed: {exc}")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, "Assistant is unavailable")

    if resp.status_code != 200:
        logger.warning(f"Gemini returned {resp.status_code}: {resp.text[:300]}")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, "Assistant is unavailable")

    data = resp.json()
    try:
        reply = data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError):
        reply = "No response from the assistant."
    return ChatResponse(reply=reply)


# ── Weather (OpenWeather) ─────────────────────────────────────────────────────

async def _openweather(path: str, params: Dict[str, Any]) -> Dict[str, Any]:
    settings = get_settings()
    if not settings.openweather_api_key:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "Weather is not configured")

    params = {**params, "units": "metric", "appid": settings.openweather_api_key}
    try:
        async with httpx.AsyncClient(timeout=_TIMEOUT) as client:
            resp = await client.get(f"{_OPENWEATHER_URL}/{path}", params=params)
    except httpx.HTTPError as exc:
        logger.warning(f"OpenWeather request failed: {exc}")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, "Weather service is unavailable")

    if resp.status_code == 404:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Location not found")
    if resp.status_code != 200:
        logger.warning(f"OpenWeather returned {resp.status_code}: {resp.text[:300]}")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, "Weather service is unavailable")
    return resp.json()


def _location_params(lat: Optional[float], lon: Optional[float], city: Optional[str]) -> Dict[str, Any]:
    if city:
        return {"q": city}
    if lat is not None and lon is not None:
        return {"lat": lat, "lon": lon}
    raise HTTPException(status.HTTP_400_BAD_REQUEST, "Provide either city or lat and lon")


@weather_router.get("/current")
async def current_weather(
    lat: Optional[float] = Query(None, ge=-90, le=90),
    lon: Optional[float] = Query(None, ge=-180, le=180),
    city: Optional[str] = Query(None, min_length=1, max_length=100),
    current_user: User = Depends(get_current_user),
) -> Dict[str, Any]:
    """Current weather (OpenWeather /weather response, metric units)."""
    return await _openweather("weather", _location_params(lat, lon, city))


@weather_router.get("/forecast")
async def forecast(
    lat: Optional[float] = Query(None, ge=-90, le=90),
    lon: Optional[float] = Query(None, ge=-180, le=180),
    city: Optional[str] = Query(None, min_length=1, max_length=100),
    current_user: User = Depends(get_current_user),
) -> Dict[str, Any]:
    """3-hourly forecast (OpenWeather /forecast response, metric units)."""
    return await _openweather("forecast", _location_params(lat, lon, city))
