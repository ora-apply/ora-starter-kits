"""Bookings: POST /api/bookings and GET /api/bookings/<id>"""

import itertools

import pytest

_day = itertools.count(1)


def unique_dates(nights=2):
    """Give every test its own dates in 2030 so tests never clash with each other."""
    start = next(_day) * 3
    month = 1 + start // 25
    day = 1 + start % 25
    return f"2030-{month:02d}-{day:02d}", f"2030-{month:02d}-{day + nights:02d}"


def booking_payload(villa_id=1, guests=2, nights=2, dates=None):
    check_in, check_out = dates or unique_dates(nights)
    return {"villa_id": villa_id, "check_in": check_in, "check_out": check_out, "guests": guests}


@pytest.mark.booking
def test_create_booking_returns_201(api):
    response = api.post_("/api/bookings", json=booking_payload(villa_id=1, guests=2, nights=3))
    assert response.status_code == 201
    booking = response.json()
    assert booking["status"] == "confirmed"
    assert booking["nights"] == 3
    assert booking["total_price"] == 3 * 85  # Garden Villa Rose costs 85 per night


@pytest.mark.booking
def test_created_booking_can_be_read_back(api):
    created = api.post_("/api/bookings", json=booking_payload(villa_id=2)).json()
    response = api.get_(f"/api/bookings/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


@pytest.mark.booking
def test_same_villa_same_dates_is_rejected_with_409(api):
    dates = unique_dates()
    first = api.post_("/api/bookings", json=booking_payload(villa_id=3, dates=dates))
    second = api.post_("/api/bookings", json=booking_payload(villa_id=3, dates=dates))
    assert first.status_code == 201
    assert second.status_code == 409


@pytest.mark.booking
@pytest.mark.parametrize("missing", ["villa_id", "check_in", "check_out", "guests"])
def test_missing_field_returns_400(api, missing):
    payload = booking_payload(villa_id=4)
    del payload[missing]
    response = api.post_("/api/bookings", json=payload)
    assert response.status_code == 400
    assert missing in response.json()["error"]


@pytest.mark.booking
def test_checkout_before_checkin_returns_400(api):
    payload = booking_payload(villa_id=4, dates=("2031-05-10", "2031-05-08"))
    response = api.post_("/api/bookings", json=payload)
    assert response.status_code == 400


@pytest.mark.booking
def test_bad_date_format_returns_400(api):
    payload = booking_payload(villa_id=4, dates=("10/05/2031", "12/05/2031"))
    response = api.post_("/api/bookings", json=payload)
    assert response.status_code == 400


@pytest.mark.booking
def test_too_many_guests_returns_400(api):
    response = api.post_("/api/bookings", json=booking_payload(villa_id=2, guests=5))  # villa 2 fits 2
    assert response.status_code == 400
    assert "at most 2 guests" in response.json()["error"]


@pytest.mark.booking
def test_booking_unknown_villa_returns_404(api):
    response = api.post_("/api/bookings", json=booking_payload(villa_id=999))
    assert response.status_code == 404


@pytest.mark.booking
def test_unknown_booking_returns_404(api):
    assert api.get_("/api/bookings/424242").status_code == 404
