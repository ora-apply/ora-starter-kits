"""Smoke tests: is the API alive and answering correctly?"""

import pytest


@pytest.mark.smoke
def test_health_returns_ok(api):
    response = api.get_("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.smoke
def test_responses_are_json(api):
    response = api.get_("/api/villas")
    assert response.headers["Content-Type"] == "application/json"


@pytest.mark.smoke
def test_unknown_endpoint_returns_404(api):
    response = api.get_("/api/does-not-exist")
    assert response.status_code == 404
    assert "error" in response.json()
