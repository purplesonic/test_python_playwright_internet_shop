from playwright.sync_api import Page
from config import base_url


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open_page(self, path: str):
        full_url = f"{base_url}{path}"
        self.page.goto(full_url)
        self.page.wait_for_load_state("networkidle")