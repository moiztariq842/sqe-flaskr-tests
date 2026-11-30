import pytest
from flask import g, url_for

from flaskr.auth import login_required

pytestmark = pytest.mark.unit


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
