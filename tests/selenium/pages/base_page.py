from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait

DEFAULT_TIMEOUT = 10


class Page:
    """Shared locators and interactions for every Flaskr page.

    Page objects only locate elements and perform actions. Assertions stay
    in the test modules.
    """

    DOCUMENT = (By.TAG_NAME, "html")
    HEADING = (By.CSS_SELECTOR, "section.content > header h1")
    FLASH = (By.CSS_SELECTOR, ".flash")

    # The navigation bar appears on every page.
    NAV_USERNAME = (By.CSS_SELECTOR, "nav li span")
    NAV_LOG_OUT = (By.LINK_TEXT, "Log Out")
    NAV_LOG_IN = (By.LINK_TEXT, "Log In")

    def __init__(self, driver, base_url=None, timeout=DEFAULT_TIMEOUT):
        self.driver = driver
        self.base_url = base_url.rstrip("/") if base_url else None
        self.wait = WebDriverWait(driver, timeout)

    def open_path(self, path):
        if self.base_url is None:
            raise ValueError("Create the page with a base_url to open paths")
        self.driver.get(f"{self.base_url}/{path.lstrip('/')}")
        self.visible(self.DOCUMENT)

    def visible(self, locator):
        return self.wait.until(conditions.visibility_of_element_located(locator))

    def is_present(self, locator):
        """Check for an element without waiting, for absence assertions."""
        return bool(self.driver.find_elements(*locator))

    def click_and_wait_for_navigation(self, locator):
        previous_document = self.driver.find_element(*self.DOCUMENT)
        self.wait.until(conditions.element_to_be_clickable(locator)).click()
        self.wait_for_new_document(previous_document)

    def wait_for_new_document(self, previous_document):
        # Forms can reload the same URL. Compare document identities without
        # sending any commands to an element from the outgoing page.
        self.wait.until(
            lambda driver: driver.find_element(*self.DOCUMENT) != previous_document
        )

    def fill(self, locator, value):
        field = self.visible(locator)
        field.clear()
        field.send_keys(value)

    def validation_message(self, locator):
        """Return the browser's built-in form validation text for a field."""
        return self.visible(locator).get_property("validationMessage")

    def log_out(self):
        self.click_and_wait_for_navigation(self.NAV_LOG_OUT)

    @property
    def heading(self):
        return self.visible(self.HEADING).text

    @property
    def flash_message(self):
        return self.visible(self.FLASH).text

    @property
    def signed_in_username(self):
        return self.visible(self.NAV_USERNAME).text

    @property
    def login_link_visible(self):
        return self.visible(self.NAV_LOG_IN).is_displayed()

    @property
    def current_path(self):
        url = self.driver.current_url
        if self.base_url and url.startswith(self.base_url):
            return url[len(self.base_url):] or "/"
        return url
