"""Unit tests for the authentication module (flaskr/auth.py).

Owner: Moiz (f243042)
"""

import pytest
from flask import g, session, url_for

from flaskr.auth import login_required
from flaskr.db import get_db

pytestmark = pytest.mark.unit


def user_count(app):
    with app.app_context():
        return get_db().execute("SELECT COUNT(*) FROM user").fetchone()[0]


# --- login_required decorator ----------------------------------------------


def test_guest_is_redirected_before_the_view_runs(app):
    @login_required
    def protected_view():
        pytest.fail("A guest reached the protected view")

    with app.test_request_context():
        g.user = None
        response = protected_view()
        assert response.status_code == 302
        assert response.headers["Location"] == url_for("auth.login")


def test_signed_in_user_reaches_view_with_route_arguments(app):
    @login_required
    def protected_view(post_id):
        return g.user["id"], post_id

    with app.test_request_context():
        g.user = {"id": 7}
        assert protected_view(post_id=18) == (7, 18)


# --- Registration ----------------------------------------------------------


@pytest.mark.parametrize(
    ("username", "password", "message"),
    [
        ("", "secret", "Username is required."),
        ("reader", "", "Password is required."),
        ("", "", "Username is required."),
    ],
)
def test_register_rejects_missing_fields(app, client, username, password, message):
    response = client.post(
        "/auth/register", data={"username": username, "password": password}
    )

    assert response.status_code == 200
    assert message in response.get_data(as_text=True)
    assert user_count(app) == 0


def test_register_accepts_single_character_credentials(app, client):
    response = client.post("/auth/register", data={"username": "a", "password": "b"})

    assert response.status_code == 302
    assert response.headers["Location"] == "/auth/login"
    assert user_count(app) == 1


def test_register_stores_a_hashed_password(app, client):
    client.post("/auth/register", data={"username": "hasher", "password": "plain"})

    with app.app_context():
        stored = get_db().execute(
            "SELECT password FROM user WHERE username = 'hasher'"
        ).fetchone()[0]
    assert stored != "plain"


def test_usernames_are_case_sensitive(app, client, seed_user):
    seed_user("Reader", "secret")

    response = client.post("/auth/register", data={"username": "reader", "password": "x"})

    assert response.status_code == 302
    assert user_count(app) == 2


# --- Login and logout ------------------------------------------------------


def test_login_stores_user_in_session(client, auth, seed_user):
    user_id = seed_user("member", "member-password")

    with client:
        response = auth.login("member", "member-password")
        assert response.headers["Location"] == "/"
        assert session["user_id"] == user_id


@pytest.mark.parametrize(
    ("username", "password", "message"),
    [
        ("stranger", "member-password", "Incorrect username."),
        ("member", "wrong-password", "Incorrect password."),
        ("", "", "Incorrect username."),
    ],
)
def test_login_rejects_bad_credentials(client, auth, seed_user, username, password, message):
    seed_user("member", "member-password")

    with client:
        response = auth.login(username, password)
        assert message in response.get_data(as_text=True)
        assert "user_id" not in session


def test_logout_clears_session(client, auth, seed_user):
    seed_user("member", "member-password")
    auth.login("member", "member-password")

    with client:
        auth.logout()
        assert "user_id" not in session
