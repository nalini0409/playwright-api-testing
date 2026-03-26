import pytest
from utils.api_client import APIClient

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def client() -> APIClient:
    return APIClient(BASE_URL)


def test_get_all_posts_returns_200(client: APIClient):
    """GET /posts should return HTTP 200 and a non-empty list."""
    response = client.get("posts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_single_post_returns_correct_id(client: APIClient):
    """GET /posts/1 should return post with id=1."""
    response = client.get("posts/1")
    assert response.status_code == 200
    post = response.json()
    assert post["id"] == 1
    assert "title" in post
    assert "body" in post


def test_create_post_returns_201(client: APIClient):
    """POST /posts should return HTTP 201 with created resource."""
    payload = {"title": "Test Post", "body": "Automated test content", "userId": 1}
    response = client.post("posts", payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Post"
    assert "id" in data


def test_update_post_returns_200(client: APIClient):
    """PUT /posts/1 should return HTTP 200 with updated data."""
    payload = {"id": 1, "title": "Updated Title", "body": "Updated body", "userId": 1}
    response = client.put("posts/1", payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"


def test_delete_post_returns_200(client: APIClient):
    """DELETE /posts/1 should return HTTP 200."""
    response = client.delete("posts/1")
    assert response.status_code == 200


def test_get_nonexistent_post_returns_404(client: APIClient):
    """GET /posts/99999 should return HTTP 404."""
    response = client.session.get(f"{BASE_URL}/posts/99999")
    assert response.status_code == 404
