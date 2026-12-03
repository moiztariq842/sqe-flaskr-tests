"""Fixtures shared by every test layer: the app, its database and test data."""

import pytest
from flaskr import create_app
from flaskr.db import get_db, init_db
from werkzeug.security import generate_password_hash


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
def seed_user(app, database):
    def create_user(username, password):
        with app.app_context():
            db = get_db()
            db.execute(
                "INSERT INTO user (username, password) VALUES (?, ?)",
                (username, generate_password_hash(password)),
            )
            db.commit()

    return create_user
