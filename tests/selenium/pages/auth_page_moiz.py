from selenium.webdriver.common.by import By

from .base_page import Page


class AccountPage(Page):
    """Registration and login forms. Both pages share the same fields."""

    REGISTER_PATH = "/auth/register"
    LOGIN_PATH = "/auth/login"

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "form input[type='submit']")

    def open_registration(self, base_url=None):
        self._open(self.REGISTER_PATH, base_url)

    def open_login(self, base_url=None):
        self._open(self.LOGIN_PATH, base_url)

    def _open(self, path, base_url):
        if base_url is not None:
            self.base_url = base_url.rstrip("/")
        self.open_path(path)

    def submit(self, username, password):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click_and_wait_for_navigation(self.SUBMIT)

    def submit_without_navigation(self, username, password):
        """Click submit when the browser is expected to block the form."""
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.visible(self.SUBMIT).click()

    def log_in(self, username, password):
        self.open_login()
        self.submit(username, password)

    def register(self, username, password):
        self.open_registration()
        self.submit(username, password)

    @property
    def password_validation_message(self):
        return self.validation_message(self.PASSWORD)

    @property
    def error_message(self):
        return self.flash_message
