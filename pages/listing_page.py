from locators import ListingLocators
from pages.base_page import BasePage


class ListingPage(BasePage):
    def unauthorized_modal_title(self) -> str:
        return self.text_of(ListingLocators.MODAL_TITLE)

    def fill_listing_form(self, listing):
        self.set_value(ListingLocators.TITLE_INPUT, listing.title)
        self.select_dropdown_option(ListingLocators.CATEGORY_INPUT, listing.category)
        self.select_condition(listing.condition)
        self.select_dropdown_option(ListingLocators.CITY_INPUT, listing.city)
        self.set_value(ListingLocators.DESCRIPTION_INPUT, listing.description)
        self.set_value(ListingLocators.PRICE_INPUT, listing.price)

    def publish(self):
        current_url = self.driver.current_url
        self.click(ListingLocators.PUBLISH_BUTTON)
        self.wait.until(lambda driver: driver.current_url != current_url)

    def select_dropdown_option(self, input_locator, option: str):
        dropdown_input = self.wait.until(lambda driver: driver.find_element(*input_locator))
        dropdown_input.find_element(*ListingLocators.DROPDOWN_ARROW_BY_INPUT).click()
        option_locator = (
            ListingLocators.DROPDOWN_OPTION_BY_TEXT[0],
            ListingLocators.DROPDOWN_OPTION_BY_TEXT[1].format(option=option),
        )
        self.click(option_locator)

    def select_condition(self, condition: str):
        condition_locator = (
            ListingLocators.CONDITION_BY_TEXT[0],
            ListingLocators.CONDITION_BY_TEXT[1].format(value=condition),
        )
        self.click(condition_locator)

    def created_listing_is_visible_in_profile(self, title: str) -> bool:
        card_locator = (
            ListingLocators.LISTING_CARD_BY_TITLE[0],
            ListingLocators.LISTING_CARD_BY_TITLE[1].format(title=title),
        )
        return self.is_visible(ListingLocators.MY_LISTINGS_TITLE) and self.is_visible(
            card_locator
        )
