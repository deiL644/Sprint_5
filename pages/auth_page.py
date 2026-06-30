from locators import AuthLocators
from pages.base_page import BasePage


class AuthPage(BasePage):
    def switch_to_registration(self):
        self.click(AuthLocators.NO_ACCOUNT_BUTTON)
        self.is_visible(AuthLocators.REGISTRATION_TITLE)

    def register(self, email: str, password: str):
        self.set_value(AuthLocators.EMAIL_INPUT, email)
        self.set_value(AuthLocators.PASSWORD_INPUT, password)
        self.set_value(AuthLocators.REPEAT_PASSWORD_INPUT, password)
        self.click(AuthLocators.CREATE_ACCOUNT_BUTTON)

    def submit_registration_with_email_only(self, email: str):
        self.set_value(AuthLocators.EMAIL_INPUT, email)
        self.click(AuthLocators.CREATE_ACCOUNT_BUTTON)

    def login(self, email: str, password: str):
        self.set_value(AuthLocators.EMAIL_INPUT, email)
        self.set_value(AuthLocators.PASSWORD_INPUT, password)
        self.click(AuthLocators.LOGIN_BUTTON)

    def are_registration_error_fields_visible(self) -> bool:
        return (
            self.is_visible(AuthLocators.EMAIL_ERROR_FIELD)
            and self.is_visible(AuthLocators.PASSWORD_ERROR_FIELD)
            and self.is_visible(AuthLocators.REPEAT_PASSWORD_ERROR_FIELD)
            and self.is_visible(AuthLocators.EMAIL_ERROR_TEXT)
        )
