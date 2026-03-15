from auth_and_reg import NAME, EMAIL, PASSWORD, WRONG_NAME
from config import login_page_path
from pages.base import BasePage
from locators.login_page_locators import login_page


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self._init_locators()
        # Отладка: выводит все атрибуты
        print("Созданные атрибуты:", [k for k in self.__dict__.keys()])

    def _init_locators(self):
        for key, locator_info in login_page.items():
            if locator_info["method"] == "locator":
                setattr(self, key, self.page.locator(locator_info["value"]))
            elif locator_info["method"] == "get_by_role":
                setattr(
                    self,
                    key,
                    self.page.get_by_role(locator_info["role"], name=locator_info.get("name"))
                )

    def open_login_page(self):
        self.open_page(login_page_path)

    def fill_login_form_on_name(self, login: str, password: str):
        self.username_input.fill(NAME)
        self.password_input.fill(PASSWORD)

    def fill_login_form_on_email(self, login: str, password: str):
        self.username_input.fill(EMAIL)
        self.password_input.fill(PASSWORD)

    def fill_login_form_on_wrong_name(self, login: str, password: str):
        self.username_input.fill(WRONG_NAME)
        self.password_input.fill(PASSWORD)

    def submit_login(self):
        self.login_button.click()

    def click_to_registration(self):
        self.registration_button.click()

    def is_login_successful(self):
        try:
            self.welcome_message.wait_for(timeout=500)
            return self.welcome_message.is_visible()
        except:
            return False

    def get_error_message(self):
        try:
            return self.error_message.inner_text()
        except:
            return ""