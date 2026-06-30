from time import time_ns

from data import Listing, User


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
