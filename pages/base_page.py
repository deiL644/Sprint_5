from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from data import BASE_URL


class BasePage:
    def __init__(self, driver, timeout: int = 20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path: str = ""):
        self.driver.get(f"{BASE_URL}{path}")

    def click(self, locator):
        self.wait.until(ec.element_to_be_clickable(locator)).click()

    def set_value(self, locator, value: str):
        def visible_element(driver):
            elements = driver.find_elements(*locator)
            for element in elements:
                if element.is_displayed():
                    return element
            return False

        element = self.wait.until(visible_element)
        element.send_keys(value)

    def text_of(self, locator) -> str:
        return self.wait.until(ec.visibility_of_element_located(locator)).text

    def is_visible(self, locator) -> bool:
        try:
            return self.wait.until(ec.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    def is_not_visible(self, locator) -> bool:
        try:
            return bool(self.wait.until(ec.invisibility_of_element_located(locator)))
        except TimeoutException:
            return False

    def current_path(self) -> str:
        return self.driver.current_url.replace(BASE_URL, "")
