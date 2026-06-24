import pytest
from selenium import webdriver

from data import generated_user
from pages.auth_page import AuthPage
from pages.header_page import HeaderPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def user():
    return generated_user()


@pytest.fixture
def registered_user(driver):
    user = generated_user()
    header_page = HeaderPage(driver)
    auth_page = AuthPage(driver)
    header_page.open()
    header_page.open_login_popup()
    auth_page.switch_to_registration()
    auth_page.register(user.email, user.password)
    header_page.logout()
    header_page.is_login_button_visible()
    return user
