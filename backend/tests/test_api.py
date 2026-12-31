"""
BriefReady API Tests

Tests API endpoints, request validation and response formatting.
"""

from fastapi.testclient import TestClient

from backend.main import app
from backend.api import routes


client = TestClient(app)


def sample_analysis_result():
    """Return a valid sample engine response."""

    return {
        "analysisId": "analysis-test-001",
        "mode": "rules_only",
        "projectType": "website",
        "findings": [],
        "brief": {
            "projectOverview": "A website for a bakery.",
            "objectives": [],
            "deliverables": ["Homepage", "Menu page"],
            "constraints": [],
            "deadline": None,
            "responsibilities": [],
            "acceptanceCriteria": [],
        },
        "checklist": [],
        "questions": [],
        "notice": None,
    }


def test_health_endpoint():
    """Health endpoint should return HTTP 200."""

    response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == "BriefReady API"
    assert data["version"] == "1.0.0"


def test_analysis_success(monkeypatch):
    """Valid analysis should return the expected response."""

    async def mock_analyze_request(text, assisted=False):
        return sample_analysis_result()

    monkeypatch.setattr(
        routes,
        "analyze_request",
        mock_analyze_request,
    )

    response = client.post(
        "/api/v1/analyses",
        json={
            "text": "I need a website for my bakery.",
            "assisted": False,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["analysisId"] == "analysis-test-001"
    assert data["projectType"] == "website"
    assert data["mode"] == "rules_only"


def test_empty_request_returns_400():
    """Empty or whitespace-only input should be rejected."""

    response = client.post(
        "/api/v1/analyses",
        json={
            "text": "   ",
            "assisted": False,
        },
    )

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "EMPTY_REQUEST"


def test_oversized_request_returns_413():
    """Requests above the configured character limit are rejected."""

    response = client.post(
        "/api/v1/analyses",
        json={
            "text": "a" * 10_001,
            "assisted": False,
        },
    )

    assert response.status_code == 413
    assert response.json()["error"]["code"] == "REQUEST_TOO_LONG"


def test_invalid_request_body_returns_422():
    """Missing required fields should return a validation error."""

    response = client.post(
        "/api/v1/analyses",
        json={
            "assisted": True,
        },
    )

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_BODY"


def test_analysis_service_failure_returns_500(monkeypatch):
    """Unexpected engine failures should return a safe error."""

    async def mock_analyze_request(text, assisted=False):
        raise RuntimeError("Internal test failure")

    monkeypatch.setattr(
        routes,
        "analyze_request",
        mock_analyze_request,
    )

    response = client.post(
        "/api/v1/analyses",
        json={
            "text": "I need a website for my bakery.",
            "assisted": False,
        },
    )

    assert response.status_code == 500
    assert response.json()["error"]["code"] == "ANALYSIS_FAILED"