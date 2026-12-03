from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as conditions

from .base_page import Page


class PostsPage(Page):
    """The blog index. Navigation bar helpers come from the base page."""

    PATH = "/"

    NEW = (By.LINK_TEXT, "New")
    ARTICLES = (By.CSS_SELECTOR, "article.post")
    TITLE = (By.CSS_SELECTOR, "header h1")
    ABOUT = (By.CSS_SELECTOR, ".about")
    BODY = (By.CSS_SELECTOR, ".body")
    EDIT = (By.LINK_TEXT, "Edit")

    def open(self):
        self.open_path(self.PATH)

    @property
    def new_post_link_present(self):
        return self.is_present(self.NEW)

    def start_post(self):
        self.click_and_wait_for_navigation(self.NEW)

    def post_contents(self):
        return [
            (article.find_element(*self.TITLE).text, article.find_element(*self.BODY).text)
            for article in self.driver.find_elements(*self.ARTICLES)
        ]

    def post_titles(self):
        return [title for title, _ in self.post_contents()]

    def author_line(self, title):
        return self._article(title).find_element(*self.ABOUT).text

    def has_edit_link(self, title):
        return bool(self._article(title).find_elements(*self.EDIT))

    def edit_post(self, title):
        previous_document = self.driver.find_element(*self.DOCUMENT)
        self._article(title).find_element(*self.EDIT).click()
        self.wait_for_new_document(previous_document)

    def _article(self, title):
        def article_with_title(driver):
            for article in driver.find_elements(*self.ARTICLES):
                if article.find_element(*self.TITLE).text == title:
                    return article
            return False

        return self.wait.until(article_with_title)


class PostEditor(Page):
    """The create and update forms for a blog post."""

    CREATE_PATH = "/create"

    TITLE = (By.ID, "title")
    BODY = (By.ID, "body")
    SAVE = (By.CSS_SELECTOR, "input[value='Save']")
    DELETE = (By.CSS_SELECTOR, "input[value='Delete']")

    def open_create(self):
        self.open_path(self.CREATE_PATH)

    def save(self, title, body):
        self.fill(self.TITLE, title)
        self.fill(self.BODY, body)
        self.click_and_wait_for_navigation(self.SAVE)

    def save_without_navigation(self, title, body):
        """Click Save when the browser is expected to block the form."""
        self.fill(self.TITLE, title)
        self.fill(self.BODY, body)
        self.visible(self.SAVE).click()

    @property
    def title_value(self):
        return self.visible(self.TITLE).get_property("value")

    @property
    def body_value(self):
        return self.visible(self.BODY).get_property("value")

    @property
    def title_validation_message(self):
        return self.validation_message(self.TITLE)

    def confirm_deletion(self):
        previous_document = self.driver.find_element(*self.DOCUMENT)
        self.wait.until(conditions.element_to_be_clickable(self.DELETE)).click()
        self.wait.until(conditions.alert_is_present()).accept()
        self.wait_for_new_document(previous_document)

    def cancel_deletion(self):
        self.wait.until(conditions.element_to_be_clickable(self.DELETE)).click()
        self.wait.until(conditions.alert_is_present()).dismiss()
