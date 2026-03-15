import pytest
from auth_and_reg import RANDOM_LOGIN, RANDOM_EMAIL, REG_PASSWORD
from pages.registration_page import RegistrationPage


@pytest.fixture
def registration_page(page):
    return RegistrationPage(page)

class TestRegistration:
    def test_registration(self, registration_page: RegistrationPage):
        registration_page.open_registration_page()

        registration_page.fill_registration_form(RANDOM_LOGIN, RANDOM_EMAIL, REG_PASSWORD)
        registration_page.click_to_registration()

        assert registration_page.is_registration_successful()
        if not registration_page.is_registration_successful():
            print("Регистрация не прошла:", registration_page.get_registration_error_message())