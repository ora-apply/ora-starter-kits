"""Villa search and filters: GET /api/villas"""

import pytest


@pytest.mark.search
def test_list_all_villas(api):
    data = api.get_("/api/villas").json()
    assert data["count"] == len(data["results"]) == 6


@pytest.mark.search
def test_filter_by_city(api):
    data = api.get_("/api/villas", params={"city": "Shiraz"}).json()
    assert data["count"] == 2
    assert all(v["city"] == "Shiraz" for v in data["results"])


@pytest.mark.search
def test_city_filter_is_case_insensitive(api):
    upper = api.get_("/api/villas", params={"city": "RASHT"}).json()
    lower = api.get_("/api/villas", params={"city": "rasht"}).json()
    assert upper["count"] == lower["count"] == 2


@pytest.mark.search
def test_unknown_city_returns_empty_list(api):
    response = api.get_("/api/villas", params={"city": "Atlantis"})
    assert response.status_code == 200
    assert response.json() == {"count": 0, "results": []}


@pytest.mark.search
def test_filter_by_guests(api):
    data = api.get_("/api/villas", params={"guests": 5}).json()
    assert all(v["guests"] >= 5 for v in data["results"])
    assert data["count"] == 2


@pytest.mark.search
def test_filter_by_max_price(api):
    data = api.get_("/api/villas", params={"max_price": 80}).json()
    assert all(v["price_per_night"] <= 80 for v in data["results"])


@pytest.mark.search
def test_combined_filters(api):
    data = api.get_("/api/villas", params={"city": "Shiraz", "max_price": 100}).json()
    assert [v["name"] for v in data["results"]] == ["Garden Villa Rose"]


@pytest.mark.search
@pytest.mark.parametrize("params, message", [
    ({"guests": "abc"}, "guests must be a whole number"),
    ({"guests": "0"}, "guests must be at least 1"),
    ({"max_price": "cheap"}, "max_price must be a number"),
])
def test_invalid_filters_return_400(api, params, message):
    response = api.get_("/api/villas", params=params)
    assert response.status_code == 400
    assert response.json()["error"] == message
