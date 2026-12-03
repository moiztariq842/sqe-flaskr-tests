import pytest

from pages.auth_page_moiz import AccountPage
from pages.posts_page_haroon import PostsPage

pytestmark = pytest.mark.ui


def test_new_user_can_register_log_in_and_log_out(driver, live_server):
    account = AccountPage(driver)
    posts = PostsPage(driver)
    username = "blog-reader"
    password = "first-reading-session"

    account.open_registration(live_server)
    account.submit(username, password)
    assert account.heading == "Log In"

    account.submit(username, password)
    assert posts.heading == "Posts"
    assert posts.signed_in_username == username

    posts.log_out()
    assert posts.heading == "Posts"
    assert posts.login_link_visible


def test_duplicate_registration_shows_error(driver, live_server, seed_user):
    username = "existing-reader"
    seed_user(username, "original-password")
    account = AccountPage(driver)

    account.open_registration(live_server)
    account.submit(username, "different-password")

    assert account.error_message == f"User {username} is already registered."
    assert account.heading == "Register"


def test_wrong_password_shows_error(driver, live_server, seed_user):
    username = "registered-reader"
    seed_user(username, "correct-password")
    account = AccountPage(driver)

    account.open_login(live_server)
    account.submit(username, "incorrect-password")

    assert account.error_message == "Incorrect password."
    assert account.heading == "Log In"
