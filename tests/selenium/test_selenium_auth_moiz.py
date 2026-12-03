"""Selenium tests for the authentication module (register, log in, log out).

Owner: Moiz (f243042)
"""

import pytest

from pages.auth_page_moiz import AccountPage

pytestmark = pytest.mark.ui


@pytest.fixture
def account(driver, live_server):
    return AccountPage(driver, live_server)


def test_new_user_can_register_log_in_and_log_out(account):
    username = "blog-reader"
    password = "first-reading-session"

    account.open_registration()
    account.submit(username, password)
    assert account.heading == "Log In"

    account.submit(username, password)
    assert account.heading == "Posts"
    assert account.signed_in_username == username

    account.log_out()
    assert account.heading == "Posts"
    assert account.login_link_visible


def test_duplicate_registration_shows_error(account, seed_user):
    username = "existing-reader"
    seed_user(username, "original-password")

    account.open_registration()
    account.submit(username, "different-password")

    assert account.error_message == f"User {username} is already registered."
    assert account.heading == "Register"


def test_wrong_password_shows_error(account, seed_user):
    username = "registered-reader"
    seed_user(username, "correct-password")

    account.open_login()
    account.submit(username, "incorrect-password")

    assert account.error_message == "Incorrect password."
    assert account.heading == "Log In"


def test_unknown_username_shows_error(account):
    account.open_login()
    account.submit("nobody-here", "any-password")

    assert account.error_message == "Incorrect username."
    assert account.heading == "Log In"


def test_empty_password_is_blocked_on_registration(account):
    account.open_registration()
    account.submit_without_navigation("new-reader", "")

    assert account.password_validation_message != ""
    assert account.heading == "Register"


def test_single_character_username_can_register_and_log_in(account):
    account.register("a", "p")
    assert account.heading == "Log In"

    account.submit("a", "p")

    assert account.signed_in_username == "a"


def test_signed_in_user_stays_signed_in_across_pages(account, signed_in):
    account.open_path("/create")
    assert account.heading == "New Post"

    account.open_path("/")

    assert account.signed_in_username == signed_in["username"]
