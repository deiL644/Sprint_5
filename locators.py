from selenium.webdriver.common.by import By


class HeaderLocators:
    LOGIN_AND_REGISTER_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Вход и регистрация']",
    )
    ADD_LISTING_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Разместить объявление']",
    )
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выйти']")
    USER_NAME = (By.CSS_SELECTOR, ".profileText.name")
    USER_AVATAR = (By.CSS_SELECTOR, ".circleSmall")


class AuthLocators:
    REGISTRATION_TITLE = (By.XPATH, "//h1[normalize-space()='Зарегистрироваться']")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    REPEAT_PASSWORD_INPUT = (By.NAME, "submitPassword")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[normalize-space()='Нет аккаунта']")
    CREATE_ACCOUNT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Создать аккаунт']",
    )
    ERROR_TEXT = (By.XPATH, "//span[normalize-space()='Ошибка']")
    EMAIL_ERROR_TEXT = (
        By.XPATH,
        "//input[@name='email']/ancestor::div[contains(@style, 'max-width')][1]/following-sibling::span[normalize-space()='Ошибка']",
    )
    EMAIL_ERROR_FIELD = (
        By.XPATH,
        "//input[@name='email']/ancestor::div[contains(@class, 'inputError')]",
    )
    PASSWORD_ERROR_FIELD = (
        By.XPATH,
        "//input[@name='password']/ancestor::div[contains(@class, 'inputError')]",
    )
    REPEAT_PASSWORD_ERROR_FIELD = (
        By.XPATH,
        "//input[@name='submitPassword']/ancestor::div[contains(@class, 'inputError')]",
    )


class ListingLocators:
    MODAL_TITLE = (By.TAG_NAME, "h1")
    TITLE_INPUT = (By.NAME, "name")
    DESCRIPTION_INPUT = (By.NAME, "description")
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_INPUT = (By.NAME, "category")
    CITY_INPUT = (By.NAME, "city")
    DROPDOWN_ARROW_BY_INPUT = (
        By.XPATH,
        "./ancestor::div[contains(@class, 'input')]/button",
    )
    DROPDOWN_OPTION_BY_TEXT = (
        By.XPATH,
        "//button[.//span[normalize-space()='{option}']]",
    )
    CONDITION_BY_TEXT = (By.XPATH, "//label[normalize-space()='{value}']")
    PUBLISH_BUTTON = (By.XPATH, "//button[normalize-space()='Опубликовать']")
    MY_LISTINGS_TITLE = (By.XPATH, "//h1[normalize-space()='Мои объявления']")
    LISTING_CARD_BY_TITLE = (By.XPATH, "//*[normalize-space()='{title}']")
