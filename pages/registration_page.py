from auth_and_reg import RANDOM_LOGIN, RANDOM_EMAIL, REG_PASSWORD
from config import registration_page_path
from pages.base import BasePage
from locators.registration_page_locators import registration_page


class RegistrationPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self._init_locators()
        # Отладка: выводит все атрибуты
        print("Созданные атрибуты:", [k for k in self.__dict__.keys() if not k.startswith("_")])

    def _init_locators(self):
        for key, locator_info in registration_page.items():
            if locator_info["method"] == "locator":
                setattr(self, key, self.page.locator(locator_info["value"]))
            elif locator_info["method"] == "get_by_role":
                setattr(
                    self,
                    key,
                    self.page.get_by_role(locator_info["role"], name=locator_info.get("name"))
                )

    def open_registration_page(self):
        self.open_page(registration_page_path)

    def fill_registration_form(self, login: str, email: str, password: str):
        self.reg_username_input.fill(RANDOM_LOGIN)
        self.reg_email_input.fill(RANDOM_EMAIL)
        self.reg_password_input.fill(REG_PASSWORD)

    def click_to_registration(self):
        self.registration_button.click()

    def is_registration_successful(self):
        try:
            self.success_registration_message.wait_for(timeout=500)
            return self.success_registration_message.is_visible()
        except:
            return False

    def get_registration_error_message(self):
        try:
            return self.error_registration_message.inner_text()
        except:
            return ""