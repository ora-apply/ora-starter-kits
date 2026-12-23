"""Single villa details: GET /api/villas/<id>"""

import pytest

REQUIRED_FIELDS = {"id", "name", "city", "guests", "price_per_night", "rating"}


@pytest.mark.villa
def test_get_existing_villa(api):
    response = api.get_("/api/villas/3")
    assert response.status_code == 200
    villa = response.json()
    assert villa["id"] == 3
    assert villa["name"] == "Mountain Lodge"


@pytest.mark.villa
def test_villa_has_all_required_fields(api):
    villa = api.get_("/api/villas/1").json()
    assert REQUIRED_FIELDS <= set(villa.keys())


@pytest.mark.villa
def test_villa_rating_is_between_0_and_5(api):
    for villa_id in range(1, 7):
        rating = api.get_(f"/api/villas/{villa_id}").json()["rating"]
        assert 0 <= rating <= 5


@pytest.mark.villa
def test_unknown_villa_returns_404(api):
    response = api.get_("/api/villas/999")
    assert response.status_code == 404
    assert response.json()["error"] == "villa not found"
