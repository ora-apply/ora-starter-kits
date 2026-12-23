"""
Optional: the same style of API tests against a PUBLIC demo API on the internet
(JSONPlaceholder, https://jsonplaceholder.typicode.com).

These tests are skipped automatically if there is no internet connection,
so the rest of the suite still runs offline.
"""

import pytest
import requests

BASE = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="module")
def online():
    try:
        requests.get(BASE + "/posts/1", timeout=8)
    except requests.RequestException:
        pytest.skip("No internet connection - external API tests skipped")
    return BASE


@pytest.mark.external
def test_get_post(online):
    response = requests.get(online + "/posts/1", timeout=8)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert {"userId", "id", "title", "body"} <= set(data.keys())


@pytest.mark.external
def test_list_posts(online):
    data = requests.get(online + "/posts", timeout=8).json()
    assert isinstance(data, list)
    assert len(data) == 100


@pytest.mark.external
def test_filter_comments_by_post(online):
    data = requests.get(online + "/comments", params={"postId": 1}, timeout=8).json()
    assert len(data) > 0
    assert all(c["postId"] == 1 for c in data)


@pytest.mark.external
def test_missing_post_returns_404(online):
    assert requests.get(online + "/posts/9999", timeout=8).status_code == 404


@pytest.mark.external
def test_create_post_returns_201(online):
    response = requests.post(online + "/posts", json={"title": "QA test", "body": "hello", "userId": 1}, timeout=8)
    assert response.status_code == 201
    assert response.json()["title"] == "QA test"
