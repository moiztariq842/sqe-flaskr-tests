import pytest

from pages.auth_page_moiz import AccountPage
from pages.posts_page_haroon import PostEditor, PostsPage

pytestmark = pytest.mark.ui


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
