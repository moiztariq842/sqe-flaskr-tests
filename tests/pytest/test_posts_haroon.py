"""Unit tests for creating, updating and deleting posts (flaskr/blog.py).

Owner: Haroon (f243084)
"""

import pytest

from flaskr.db import get_db

pytestmark = pytest.mark.unit


def post_count(app):
    with app.app_context():
        return get_db().execute("SELECT COUNT(*) FROM post").fetchone()[0]


@pytest.fixture
def writer(seed_user, auth):
    user_id = seed_user("writer", "writer-password")
    auth.login("writer", "writer-password")
    return user_id


@pytest.mark.parametrize("path", ["/create", "/1/update", "/1/delete"])
def test_guest_is_redirected_to_login(client, seed_user, seed_post, path):
    seed_post(seed_user("owner", "pw"), "A post")

    response = client.post(path)

    assert response.headers["Location"] == "/auth/login"


def test_index_lists_posts_with_author(client, seed_user, seed_post):
    seed_post(seed_user("author", "pw"), "Visible title", "Visible body")

    page = client.get("/").get_data(as_text=True)

    assert "Visible title" in page
    assert "Visible body" in page
    assert "by author on" in page


def test_create_requires_title(app, client, writer):
    response = client.post("/create", data={"title": "", "body": "No title"})

    assert "Title is required." in response.get_data(as_text=True)
    assert post_count(app) == 0


def test_create_with_empty_body_succeeds(app, client, writer):
    response = client.post("/create", data={"title": "Only a title", "body": ""})

    assert response.headers["Location"] == "/"
    assert post_count(app) == 1


def test_update_changes_post(client, writer, seed_post, fetch_post):
    post_id = seed_post(writer, "Old", "Old body")

    client.post(f"/{post_id}/update", data={"title": "New", "body": "New body"})

    post = fetch_post(post_id)
    assert (post["title"], post["body"]) == ("New", "New body")


def test_update_requires_title(client, writer, seed_post, fetch_post):
    post_id = seed_post(writer, "Keep me", "Body")

    response = client.post(f"/{post_id}/update", data={"title": "", "body": "x"})

    assert "Title is required." in response.get_data(as_text=True)
    assert fetch_post(post_id)["title"] == "Keep me"


def test_non_author_cannot_update_or_delete(client, writer, seed_user, seed_post, fetch_post):
    post_id = seed_post(seed_user("someone-else", "pw"), "Not yours", "Body")

    assert client.post(f"/{post_id}/update", data={"title": "x", "body": "y"}).status_code == 403
    assert client.post(f"/{post_id}/delete").status_code == 403
    assert fetch_post(post_id)["title"] == "Not yours"


@pytest.mark.parametrize("path", ["/99/update", "/99/delete"])
def test_missing_post_returns_404(client, writer, path):
    assert client.post(path, data={"title": "x", "body": "y"}).status_code == 404


def test_delete_removes_post(client, writer, seed_post, fetch_post):
    post_id = seed_post(writer, "Delete me")

    response = client.post(f"/{post_id}/delete")

    assert response.headers["Location"] == "/"
    assert fetch_post(post_id) is None


def test_delete_rejects_get_requests(client, writer, seed_post, fetch_post):
    post_id = seed_post(writer, "Safe from GET")

    assert client.get(f"/{post_id}/delete").status_code == 405
    assert fetch_post(post_id) is not None
