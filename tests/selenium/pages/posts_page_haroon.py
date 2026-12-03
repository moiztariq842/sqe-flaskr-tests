from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as conditions

from .base_page import Page


class PostsPage(Page):
    USERNAME = (By.CSS_SELECTOR, "nav li span")
    LOG_OUT = (By.LINK_TEXT, "Log Out")
    LOG_IN = (By.LINK_TEXT, "Log In")
    NEW = (By.LINK_TEXT, "New")
    ARTICLES = (By.CSS_SELECTOR, "article.post")
    TITLE = (By.CSS_SELECTOR, "header h1")
    BODY = (By.CSS_SELECTOR, ".body")
    EDIT = (By.LINK_TEXT, "Edit")

    @property
    def signed_in_username(self):
        return self.visible(self.USERNAME).text

    @property
    def login_link_visible(self):
        return self.visible(self.LOG_IN).is_displayed()

    def log_out(self):
        self.click_and_wait_for_navigation(self.LOG_OUT)

    def start_post(self):
        self.click_and_wait_for_navigation(self.NEW)

    def post_contents(self):
        return [
            (article.find_element(*self.TITLE).text, article.find_element(*self.BODY).text)
            for article in self.driver.find_elements(*self.ARTICLES)
        ]

    def edit_post(self, title):
        def edit_link_for_title(driver):
            for article in driver.find_elements(*self.ARTICLES):
                if article.find_element(*self.TITLE).text == title:
                    return article.find_element(*self.EDIT)
            return False

        self.wait.until(edit_link_for_title).click()


class PostEditor(Page):
    TITLE = (By.ID, "title")
    BODY = (By.ID, "body")
    SAVE = (By.CSS_SELECTOR, "input[value='Save']")
    DELETE = (By.CSS_SELECTOR, "input[value='Delete']")

    def save(self, title, body):
        self.fill(self.TITLE, title)
        self.fill(self.BODY, body)
        self.click_and_wait_for_navigation(self.SAVE)

    def confirm_deletion(self):
        previous_document = self.driver.find_element(*self.DOCUMENT)
        button = self.wait.until(conditions.element_to_be_clickable(self.DELETE))
        button.click()
        self.wait.until(conditions.alert_is_present()).accept()
        self.wait_for_new_document(previous_document)
