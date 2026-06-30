import pytest
from selenium import webdriver

from data import TEST_USER


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def registered_user():
    return TEST_USER
