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


# --- Blog posts ------------------------------------------------------------


@pytest.fixture
def seed_post(app, database):
    """Return a factory that inserts a post for an author and returns its id."""

    def create_post(author_id, title, body=""):
        with app.app_context():
            db = get_db()
            cursor = db.execute(
                "INSERT INTO post (title, body, author_id) VALUES (?, ?, ?)",
                (title, body, author_id),
            )
            db.commit()
            return cursor.lastrowid

    return create_post


@pytest.fixture
def fetch_post(app):
    """Return a function that reads a post row straight from the database."""

    def read(post_id):
        with app.app_context():
            return get_db().execute(
                "SELECT * FROM post WHERE id = ?", (post_id,)
            ).fetchone()

    return read


# --- Command-line options --------------------------------------------------
# pytest only reads options from the top-level conftest, so the Selenium
# browser options live here and are used by tests/selenium/conftest.py.

SUPPORTED_BROWSERS = ("chrome", "edge", "firefox")


def pytest_addoption(parser):
    group = parser.getgroup("flaskr-ui", "Selenium browser options")
    group.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=SUPPORTED_BROWSERS,
        help="Browser for Selenium tests (default: chrome).",
    )
    group.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Show the browser window instead of running headless.",
    )
