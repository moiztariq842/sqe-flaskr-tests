"""Unit tests for the database helpers (flaskr/db.py) and app factory.

Owner: Moiz (f243042)
"""

import sqlite3

import pytest

from flaskr.db import get_db

pytestmark = pytest.mark.unit


def test_get_db_reuses_connection_within_context(app):
    with app.app_context():
        assert get_db() is get_db()


def test_connection_is_closed_after_context(app):
    with app.app_context():
        db = get_db()

    with pytest.raises(sqlite3.ProgrammingError, match="closed"):
        db.execute("SELECT 1")


def test_rows_can_be_read_by_column_name(app, seed_user):
    seed_user("named", "pw")

    with app.app_context():
        row = get_db().execute("SELECT username FROM user").fetchone()

    assert row["username"] == "named"


def test_init_db_command_creates_empty_tables(app, runner, seed_user):
    seed_user("will-be-cleared", "pw")

    # init-db is a plain click command, so the test provides the app context.
    with app.app_context():
        result = runner.invoke(args=["init-db"])

    assert result.exit_code == 0, result.output
    assert "Initialized the database." in result.output
    with app.app_context():
        assert get_db().execute("SELECT COUNT(*) FROM user").fetchone()[0] == 0


def test_hello_route_responds(client):
    response = client.get("/hello")

    assert response.status_code == 200
    assert response.get_data(as_text=True) == "Hello, World!"
