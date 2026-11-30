from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait


class Page:
    DOCUMENT = (By.TAG_NAME, "html")
    HEADING = (By.CSS_SELECTOR, "section.content > header h1")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def visible(self, locator):
        return self.wait.until(conditions.visibility_of_element_located(locator))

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

    @property
    def heading(self):
        return self.visible(self.HEADING).text
