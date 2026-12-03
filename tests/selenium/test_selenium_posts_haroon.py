"""Selenium tests for the blog posts module (create, edit, delete).

Owner: Haroon (f243084)
"""

import pytest

from pages.auth_page_moiz import AccountPage
from pages.posts_page_haroon import PostEditor, PostsPage

pytestmark = pytest.mark.ui


@pytest.fixture
def posts(driver, live_server):
    return PostsPage(driver, live_server)


@pytest.fixture
def editor(driver, live_server):
    return PostEditor(driver, live_server)


def test_author_can_publish_edit_and_delete_a_post(driver, live_server, seed_user):
    username = "garden-writer"
    password = "writers-password"
    seed_user(username, password)
    account = AccountPage(driver)
    posts = PostsPage(driver)
    editor = PostEditor(driver)

    account.open_login(live_server)
    account.submit(username, password)
    posts.start_post()
    editor.save("Garden journal", "The first seeds went in today.")

    assert posts.heading == "Posts"
    assert posts.post_contents() == [("Garden journal", "The first seeds went in today.")]

    posts.edit_post("Garden journal")
    editor.save("Garden update", "Three seedlings have appeared.")

    assert posts.heading == "Posts"
    assert posts.post_contents() == [("Garden update", "Three seedlings have appeared.")]

    posts.edit_post("Garden update")
    editor.confirm_deletion()

    assert posts.heading == "Posts"
    assert posts.post_contents() == []


def test_published_post_shows_its_author(signed_in, posts, editor):
    editor.open_create()
    editor.save("Signed post", "Who wrote this?")

    assert posts.author_line("Signed post").startswith(f"by {signed_in['username']} on ")


def test_post_with_empty_body_is_published(signed_in, posts, editor):
    editor.open_create()
    editor.save("Title only", "")

    assert ("Title only", "") in posts.post_contents()


def test_empty_title_is_blocked_before_submission(signed_in, posts, editor):
    editor.open_create()
    editor.save_without_navigation("", "A body without a title")

    assert editor.title_validation_message != ""
    assert editor.heading == "New Post"
    posts.open()
    assert posts.post_titles() == []


def test_edit_form_is_prefilled_with_the_post(signed_in, seed_post, posts, editor):
    seed_post(signed_in["id"], "Draft title", "Draft body")

    posts.open()
    posts.edit_post("Draft title")

    assert editor.heading == 'Edit "Draft title"'
    assert editor.title_value == "Draft title"
    assert editor.body_value == "Draft body"


def test_deleting_one_post_keeps_the_others(signed_in, seed_post, posts, editor):
    seed_post(signed_in["id"], "Short-lived post", "Remove me")
    seed_post(signed_in["id"], "Keeper", "Stay")

    posts.open()
    posts.edit_post("Short-lived post")
    editor.confirm_deletion()

    assert posts.post_titles() == ["Keeper"]


def test_cancelling_delete_keeps_the_post(signed_in, seed_post, posts, editor):
    seed_post(signed_in["id"], "Still here", "Not deleted")

    posts.open()
    posts.edit_post("Still here")
    editor.cancel_deletion()

    assert editor.heading == 'Edit "Still here"'
    posts.open()
    assert posts.post_titles() == ["Still here"]


def test_only_the_author_sees_the_edit_link(signed_in, seed_user, seed_post, posts):
    other_id = seed_user("other-writer", "other-password")
    seed_post(other_id, "Someone else's post", "Hands off")
    seed_post(signed_in["id"], "My own post", "Mine")

    posts.open()

    assert posts.has_edit_link("My own post")
    assert not posts.has_edit_link("Someone else's post")


def test_guest_cannot_create_posts(posts, editor):
    posts.open()
    assert not posts.new_post_link_present

    editor.open_create()

    assert editor.heading == "Log In"
    assert editor.current_path == "/auth/login"
