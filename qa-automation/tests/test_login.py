"""Login: POST /api/login"""

import pytest

VALID_USER = {"email": "qa.test@example.com", "password": "Passw0rd!"}


@pytest.mark.login
def test_login_with_valid_credentials(api):
    response = api.post_("/api/login", json=VALID_USER)
    assert response.status_code == 200
    assert response.json()["token"]


@pytest.mark.login
def test_login_with_wrong_password(api):
    response = api.post_("/api/login", json={**VALID_USER, "password": "wrong"})
    assert response.status_code == 401
    assert response.json()["error"] == "invalid email or password"


@pytest.mark.login
@pytest.mark.parametrize("payload", [
    {"email": "qa.test@example.com"},
    {"password": "Passw0rd!"},
    {},
])
def test_login_with_missing_fields(api, payload):
    response = api.post_("/api/login", json=payload)
    assert response.status_code == 400
