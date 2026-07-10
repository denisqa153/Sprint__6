import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    """Базовый класс для всех страниц проекта. Содержит общие методы-обертки над Selenium."""

    def __init__(self, driver):
        self.driver = driver

    def find_element_with_wait(self, locator, time=10):
        """Ожидает появление элемента в DOM дереве страницы"""
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator)
        )

    def find_element_visible_with_wait(self, locator, time=10):
        """Ожидает, пока элемент станет видимым на экране"""
        return WebDriverWait(self.driver, time).until(
            EC.visibility_of_element_located(locator)
        )

    def find_elements_present_with_wait(self, locator, time=10):
        """Ожидает появление списка элементов в DOM дереве"""
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_all_elements_located(locator)
        )

    def click_element(self, locator, time=10):
        """Ожидает кликабельности элемента и нажимает на него"""
        element = WebDriverWait(self.driver, time).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def send_keys_to_element(self, locator, text, time=10):
        """Ожидает появление поля и вводит в него текст"""
        element = self.find_element_visible_with_wait(locator, time)
        element.send_keys(text)

    def get_element_text(self, locator, time=10):
        """Ожидает видимости элемента и забирает его текстовое содержимое"""
        element = self.find_element_visible_with_wait(locator, time)
        return element.text

    def scroll_to_element(self, element):
        """Нативно подкатывает страницу к элементу (для Mac)"""
        element.location_once_scrolled_into_view

    def scroll_by_pixels(self, x, y):
        """Смещает скролл страницы на заданное количество пикселей"""
        self.driver.execute_script(f"window.scrollBy({x}, {y});")
