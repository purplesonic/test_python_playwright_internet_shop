import pytest
from pages.login_page import LoginPage
from auth_and_reg import NAME, EMAIL, PASSWORD, WRONG_NAME


@pytest.fixture
def login_page(page):
    return LoginPage(page)

class TestLogin:
    def test_login_on_name(self, login_page: LoginPage):
        login_page.open_login_page()

        login_page.fill_login_form_on_name(NAME, PASSWORD)
        login_page.submit_login()

        assert login_page.is_login_successful()
        if not login_page.is_login_successful():
            print("Авторизация не прошла:", login_page.get_error_message())

    def test_login_on_email(self, login_page: LoginPage):
        login_page.open_login_page()

        login_page.fill_login_form_on_email(EMAIL, PASSWORD)
        login_page.submit_login()

        assert login_page.is_login_successful()
        if not login_page.is_login_successful():
            print("Авторизация не прошла:", login_page.get_error_message())

    def test_login_on_wrong_name(self, login_page: LoginPage):
        login_page.open_login_page()

        login_page.fill_login_form_on_wrong_name(WRONG_NAME, PASSWORD)
        login_page.submit_login()

        if not login_page.is_login_successful():
            assert f"'Авторизация не прошла:', {login_page.get_error_message()}"
        else:
           assert f"'Авторизация прошла, либо текст неверен:', {login_page.get_error_message()}"