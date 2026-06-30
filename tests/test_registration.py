from data import EXPECTED_USER_NAME, INVALID_EMAIL
from helpers import generated_user
from pages.auth_page import AuthPage
from pages.header_page import HeaderPage


class TestRegistration:
    def test_user_can_register(self, driver):
        user = generated_user()
        header_page = HeaderPage(driver)
        auth_page = AuthPage(driver)
        header_page.open()
        header_page.open_login_popup()
        auth_page.switch_to_registration()
        auth_page.register(user.email, user.password)
        actual_result = (header_page.user_name(), header_page.is_user_avatar_visible())
        expected_result = (EXPECTED_USER_NAME, True)
        assert actual_result == expected_result

    def test_registration_with_invalid_email_shows_error(self, driver):
        header_page = HeaderPage(driver)
        auth_page = AuthPage(driver)
        header_page.open()
        header_page.open_login_popup()
        auth_page.switch_to_registration()
        auth_page.submit_registration_with_email_only(INVALID_EMAIL)
        actual_result = auth_page.are_registration_error_fields_visible()
        expected_result = True
        assert actual_result == expected_result

    def test_registration_existing_user_shows_error(self, driver, registered_user):
        header_page = HeaderPage(driver)
        auth_page = AuthPage(driver)
        header_page.open()
        header_page.open_login_popup()
        auth_page.switch_to_registration()
        auth_page.register(registered_user.email, registered_user.password)
        actual_result = auth_page.are_registration_error_fields_visible()
        expected_result = True
        assert actual_result == expected_result
