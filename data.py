from dataclasses import dataclass
from time import time_ns


BASE_URL = "https://qa-desk.education-services.ru"
DEFAULT_PASSWORD = "Password123"
EXPECTED_USER_NAME = "User."
INVALID_EMAIL = "invalid-email"


@dataclass(frozen=True)
class User:
    email: str
    password: str = DEFAULT_PASSWORD


@dataclass(frozen=True)
class Listing:
    title: str
    description: str
    price: str
    category: str = "Книги"
    city: str = "Санкт-Петербург"
    condition: str = "Б/У"


def generate_email() -> str:
    return f"user{time_ns()}@mail.ru"


def generated_user() -> User:
    return User(email=generate_email())


def generated_listing() -> Listing:
    return Listing(
        title=f"Товар {str(time_ns())[-6:]}",
        description="Описание товара для автотеста",
        price="1200",
    )
