from unittest.mock import Mock

import pytest
from flask import g
from werkzeug.exceptions import Forbidden, NotFound

from flaskr import blog

pytestmark = pytest.mark.unit


@pytest.fixture
def lookup(monkeypatch):
    connection = Mock()
    monkeypatch.setattr(blog, "get_db", lambda: connection)
    return connection


def test_author_can_retrieve_own_post(app, lookup):
    post = {"id": 18, "author_id": 7, "title": "Garden notes"}
    lookup.execute.return_value.fetchone.return_value = post

    with app.app_context():
        g.user = {"id": 7}
        assert blog.get_post(18) is post

    assert lookup.execute.call_args.args[1] == (18,)


@pytest.mark.parametrize("post_id", [0, 246])
def test_missing_post_raises_not_found(app, lookup, post_id):
    lookup.execute.return_value.fetchone.return_value = None

    with app.app_context(), pytest.raises(NotFound):
        blog.get_post(post_id)

    assert lookup.execute.call_args.args[1] == (post_id,)


def test_another_user_cannot_retrieve_post_with_ownership_check(app, lookup):
    lookup.execute.return_value.fetchone.return_value = {"id": 18, "author_id": 7}

    with app.app_context():
        g.user = {"id": 12}
        with pytest.raises(Forbidden):
            blog.get_post(18)


def test_read_without_author_check_returns_post(app, lookup):
    post = {"id": 18, "author_id": 7}
    lookup.execute.return_value.fetchone.return_value = post

    with app.app_context():
        g.user = None
        assert blog.get_post(18, check_author=False) is post
