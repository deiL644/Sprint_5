from data import EXPECTED_USER_NAME
from pages.auth_page import AuthPage
from pages.header_page import HeaderPage


class TestLogin:
    def test_user_can_login(self, driver, registered_user):
        header_page = HeaderPage(driver)
        auth_page = AuthPage(driver)
        header_page.open()
        header_page.open_login_popup()
        auth_page.login(registered_user.email, registered_user.password)
        actual_result = (header_page.user_name(), header_page.is_user_avatar_visible())
        expected_result = (EXPECTED_USER_NAME, True)
        assert actual_result == expected_result
