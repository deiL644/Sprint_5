from locators import HeaderLocators
from pages.base_page import BasePage


class HeaderPage(BasePage):
    def open_login_popup(self):
        self.click(HeaderLocators.LOGIN_AND_REGISTER_BUTTON)

    def open_create_listing(self):
        self.click(HeaderLocators.ADD_LISTING_BUTTON)

    def logout(self):
        self.click(HeaderLocators.LOGOUT_BUTTON)

    def open_profile(self):
        self.click(HeaderLocators.USER_AVATAR)

    def user_name(self) -> str:
        return self.text_of(HeaderLocators.USER_NAME)

    def is_user_avatar_visible(self) -> bool:
        return self.is_visible(HeaderLocators.USER_AVATAR)

    def is_user_avatar_hidden(self) -> bool:
        return self.is_not_visible(HeaderLocators.USER_AVATAR)

    def is_login_button_visible(self) -> bool:
        return self.is_visible(HeaderLocators.LOGIN_AND_REGISTER_BUTTON)

    def is_user_name_hidden(self) -> bool:
        return self.is_not_visible(HeaderLocators.USER_NAME)
