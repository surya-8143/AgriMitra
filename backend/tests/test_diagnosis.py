"""
Diagnosis Tests

NOTE: AI/ML model integration is TODO - these tests cover API structure only.
"""
import pytest
from httpx import AsyncClient
from PIL import UnidentifiedImageError

from app.config import get_settings
from app.routes import farmer


@pytest.mark.asyncio
async def test_diagnosis_history_empty(auth_client: AsyncClient):
    """Test getting empty diagnosis history."""
    response = await auth_client.get("/diagnosis/history")
    assert response.status_code == 200
    data = response.json()
    assert "diagnoses" in data
    assert isinstance(data["diagnoses"], list)


@pytest.mark.asyncio
async def test_diagnosis_history_pagination(auth_client: AsyncClient):
    """Test diagnosis history pagination parameters."""
    response = await auth_client.get("/diagnosis/history?page=1&page_size=10")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "page" in data


@pytest.mark.asyncio
async def test_diagnosis_unauthorized(client: AsyncClient):
    """Test diagnosis endpoints require authentication."""
    response = await client.get("/diagnosis/history")
    assert response.status_code == 401  # OAuth2 returns 401 for missing auth


@pytest.mark.asyncio
@pytest.mark.parametrize("error, status_code, reason", [
    (RuntimeError("no model is loaded"), 503, "model is not available"),
    (UnidentifiedImageError("not a photo"), 422, "could not be read"),
])
async def test_predict_failure_is_readable_in_a_browser(
    auth_client: AsyncClient, monkeypatch, error, status_code, reason
):
    """Without CORS headers, the web app could not show why there is no diagnosis."""
    class Storage:
        async def save_upload(self, **kwargs):
            return "/uploads/images/leaf.jpg", "image"

    class FailingDiagnosis:
        async def process_diagnosis(self, **kwargs):
            raise error

    monkeypatch.setattr(farmer, "get_storage_service", Storage)
    monkeypatch.setattr(farmer, "get_diagnosis_service", FailingDiagnosis)

    response = await auth_client.post(
        "/diagnosis/predict",
        files={"file": ("leaf.jpg", b"photo", "image/jpeg")},
        headers={"Origin": get_settings().cors_origins[0]},
    )

    assert response.status_code == status_code
    assert reason in response.json()["detail"]
    assert "access-control-allow-origin" in response.headers


# ============== TODO: AI/ML Integration ==============
# The following tests are placeholders for when AI model is integrated:
#
# - test_diagnosis_predict_with_image: Upload real image, get disease prediction
# - test_diagnosis_confidence_threshold: Verify confidence scoring
# - test_diagnosis_treatment_plan: Verify treatment recommendations
# - test_diagnosis_model_loading: Verify ML model loads correctly
