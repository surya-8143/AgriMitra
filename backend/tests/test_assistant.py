"""
Tests for the assistant (Gemini) and weather (OpenWeather) proxy endpoints.
External APIs are mocked; no network calls are made.
"""
import httpx
import pytest
from httpx import AsyncClient

from app.config import get_settings
from app.routes import assistant as assistant_module


class _FakeAsyncClient:
    """Stand-in for httpx.AsyncClient that records the call and returns a canned response."""

    calls = []

    def __init__(self, response: httpx.Response):
        self._response = response

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def post(self, url, **kwargs):
        _FakeAsyncClient.calls.append(("POST", url, kwargs))
        return self._response

    async def get(self, url, **kwargs):
        _FakeAsyncClient.calls.append(("GET", url, kwargs))
        return self._response


@pytest.fixture
def fake_upstream(monkeypatch):
    def _install(status_code: int, payload: dict):
        _FakeAsyncClient.calls = []
        resp = httpx.Response(status_code, json=payload)
        monkeypatch.setattr(
            assistant_module.httpx, "AsyncClient", lambda *a, **k: _FakeAsyncClient(resp)
        )
        return _FakeAsyncClient.calls
    return _install


@pytest.fixture
def keys(monkeypatch):
    settings = get_settings()
    monkeypatch.setattr(settings, "gemini_api_key", "test-gemini-key")
    monkeypatch.setattr(settings, "openweather_api_key", "test-ow-key")
    return settings


class TestAssistantAPI:

    @pytest.mark.asyncio
    async def test_chat_requires_auth(self, client: AsyncClient):
        response = await client.post("/assistant/chat", json={"prompt": "hi"})
        assert response.status_code in (401, 403)

    @pytest.mark.asyncio
    async def test_chat_unconfigured(self, auth_client: AsyncClient, monkeypatch):
        monkeypatch.setattr(get_settings(), "gemini_api_key", "")
        response = await auth_client.post("/assistant/chat", json={"prompt": "hi"})
        assert response.status_code == 503

    @pytest.mark.asyncio
    async def test_chat_success_keeps_key_server_side(self, auth_client: AsyncClient, keys, fake_upstream):
        calls = fake_upstream(200, {"candidates": [{"content": {"parts": [{"text": "Water early."}]}}]})
        response = await auth_client.post(
            "/assistant/chat", json={"prompt": "When to irrigate?", "language": "Hindi"}
        )
        assert response.status_code == 200
        assert response.json() == {"reply": "Water early."}
        _, url, kwargs = calls[0]
        assert "key=" not in url  # key sent as header, not in the URL
        assert kwargs["headers"]["x-goog-api-key"] == "test-gemini-key"
        assert "Hindi" in kwargs["json"]["contents"][0]["parts"][0]["text"]

    @pytest.mark.asyncio
    async def test_chat_upstream_error(self, auth_client: AsyncClient, keys, fake_upstream):
        fake_upstream(500, {"error": "boom"})
        response = await auth_client.post("/assistant/chat", json={"prompt": "hi"})
        assert response.status_code == 502


class TestWeatherAPI:

    @pytest.mark.asyncio
    async def test_weather_requires_auth(self, client: AsyncClient):
        response = await client.get("/weather/current", params={"city": "Pune"})
        assert response.status_code in (401, 403)

    @pytest.mark.asyncio
    async def test_weather_needs_location(self, auth_client: AsyncClient, keys):
        response = await auth_client.get("/weather/current")
        assert response.status_code == 400

    @pytest.mark.asyncio
    async def test_current_by_coords(self, auth_client: AsyncClient, keys, fake_upstream):
        calls = fake_upstream(200, {"name": "Pune", "main": {"temp": 30}})
        response = await auth_client.get("/weather/current", params={"lat": 18.5, "lon": 73.8})
        assert response.status_code == 200
        assert response.json()["name"] == "Pune"
        _, url, kwargs = calls[0]
        assert url.endswith("/weather")
        assert kwargs["params"]["appid"] == "test-ow-key"
        assert kwargs["params"]["units"] == "metric"

    @pytest.mark.asyncio
    async def test_forecast_city_not_found(self, auth_client: AsyncClient, keys, fake_upstream):
        fake_upstream(404, {"message": "city not found"})
        response = await auth_client.get("/weather/forecast", params={"city": "Nowhere"})
        assert response.status_code == 404
