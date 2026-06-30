from dataclasses import dataclass


BASE_URL = "https://qa-desk.education-services.ru"
DEFAULT_PASSWORD = "Password123"
EXPECTED_USER_NAME = "User."
INVALID_EMAIL = "invalid-email"
UNAUTHORIZED_LISTING_MODAL_TITLE = "Чтобы разместить объявление, авторизуйтесь"


@dataclass(frozen=True)
class User:
    email: str
    password: str = DEFAULT_PASSWORD


TEST_USER = User(email="user900900@mail.ru", password=DEFAULT_PASSWORD)


@dataclass(frozen=True)
class Listing:
    title: str
    description: str
    price: str
    category: str = "Книги"
    city: str = "Санкт-Петербург"
    condition: str = "Б/У"
