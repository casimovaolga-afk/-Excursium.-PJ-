from selenium.webdriver.common.by import By
from pages_base_page import BasePage

class ExcursionsPage(BasePage):
    FILTER_CLASS = (By.NAME, "class")  # пример
    SHOW_MORE_BUTTON = (By.XPATH, "//button[text()='Показать больше']")

    def apply_class_filter(self, value):
        filter_element = self.find_element(self.FILTER_CLASS)
        filter_element.send_keys(value)

    def click_show_more(self):
        self.click(self.SHOW_MORE_BUTTON)
