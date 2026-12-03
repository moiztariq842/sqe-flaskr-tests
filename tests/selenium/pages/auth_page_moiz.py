from selenium.webdriver.common.by import By

from .base_page import Page


class AccountPage(Page):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "form input[type='submit']")
    ERROR = (By.CSS_SELECTOR, ".flash")

    def open_registration(self, base_url):
        self.driver.get(f"{base_url.rstrip('/')}/auth/register")

    def open_login(self, base_url):
        self.driver.get(f"{base_url.rstrip('/')}/auth/login")

    def submit(self, username, password):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click_and_wait_for_navigation(self.SUBMIT)

    @property
    def error_message(self):
        return self.visible(self.ERROR).text
