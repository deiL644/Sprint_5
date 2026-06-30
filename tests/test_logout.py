from data import TEST_USER
from pages.auth_page import AuthPage
from pages.header_page import HeaderPage


class TestLogout:
    def test_user_can_logout(self, driver):
        header_page = HeaderPage(driver)
        auth_page = AuthPage(driver)
        header_page.open()
        header_page.open_login_popup()
        auth_page.login(TEST_USER.email, TEST_USER.password)
        header_page.logout()
        actual_result = (
            header_page.is_login_button_visible(),
            header_page.is_user_name_hidden(),
            header_page.is_user_avatar_hidden(),
        )
        expected_result = (True, True, True)
        assert actual_result == expected_result
