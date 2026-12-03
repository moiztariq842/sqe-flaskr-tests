"""Fixtures shared by every test layer: the app, its database and test data."""

import pytest
from flaskr import create_app
from flaskr.db import get_db, init_db
from werkzeug.security import generate_password_hash


# --- Application -----------------------------------------------------------


@pytest.fixture
def app(tmp_path):
    return create_app(
        {"TESTING": True, "DATABASE": str(tmp_path / "flaskr.sqlite")}
    )


@pytest.fixture
def database(app):
    with app.app_context():
        init_db()


@pytest.fixture
def client(app, database):
    return app.test_client()


@pytest.fixture
def runner(app):
    return app.test_cli_runner()


# --- Users and sessions ----------------------------------------------------


@pytest.fixture
def seed_user(app, database):
    """Return a factory that inserts a user and returns its id."""

    def create_user(username, password):
        with app.app_context():
            db = get_db()
            cursor = db.execute(
                "INSERT INTO user (username, password) VALUES (?, ?)",
                (username, generate_password_hash(password)),
            )
            db.commit()
            return cursor.lastrowid

    return create_user


@pytest.fixture
def auth(client):
    """Log in and out through the Flask test client."""

    class AuthActions:
        def login(self, username, password):
            return client.post(
                "/auth/login", data={"username": username, "password": password}
            )

        def logout(self):
            return client.get("/auth/logout")

    return AuthActions()
