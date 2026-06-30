from data import UNAUTHORIZED_LISTING_MODAL_TITLE
from helpers import generated_listing
from pages.auth_page import AuthPage
from pages.header_page import HeaderPage
from pages.listing_page import ListingPage


class TestCreateListing:
    def test_unauthorized_user_sees_login_modal_when_creating_listing(self, driver):
        header_page = HeaderPage(driver)
        listing_page = ListingPage(driver)
        header_page.open()
        header_page.open_create_listing()
        actual_result = listing_page.unauthorized_modal_title()
        expected_result = UNAUTHORIZED_LISTING_MODAL_TITLE
        assert actual_result == expected_result

    def test_authorized_user_can_create_listing(self, driver, registered_user):
        listing = generated_listing()
        header_page = HeaderPage(driver)
        auth_page = AuthPage(driver)
        listing_page = ListingPage(driver)
        header_page.open()
        header_page.open_login_popup()
        auth_page.login(registered_user.email, registered_user.password)
        header_page.is_user_avatar_visible()
        header_page.open_create_listing()
        listing_page.fill_listing_form(listing)
        listing_page.publish()
        header_page.open_profile()
        actual_result = listing_page.created_listing_is_visible_in_profile(listing.title)
        expected_result = True
        assert actual_result == expected_result
