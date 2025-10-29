# pages/pages_landing_page.py

from .pages_base_page import BasePage
from selenium.webdriver.common.by import By

class LandingPage(BasePage):
    # Локаторы
    SEARCH_INPUT = (By.ID, "search-input")  # пример
    SEARCH_BUTTON = (By.ID, "search-button")  # пример

    # Методы
    def enter_search_text(self, text):
        search_input = self.driver.find_element(*self.SEARCH_INPUT)
        search_input.clear()
        search_input.send_keys(text)

    def click_search(self):
        self.driver.find_element(*self.SEARCH_BUTTON).click()

    def search_for_excursion(self, text):
        self.enter_search_text(text)
        self.click_search()
