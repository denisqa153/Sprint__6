import time
import allure
from page.base_page import BasePage  # 1. Импортируем созданный базовый класс
from locators.main_page_locators import MainPageLocators


class MainPageScooter(BasePage):  # 2.  Наследуемся от базового класса
    """Класс методов-действий главной страницы сервиса Самокат"""

    @allure.step('Кликнуть по стрелочке вопроса в аккордеоне FAQ')
    @allure.step('Кликнуть по стрелочке вопроса в аккордеоне FAQ')
    def click_question(self, question_number):
        buttons = self.find_elements_present_with_wait(MainPageLocators.FAQ_BUTTONS, time=5)
        buttons[question_number].click()
        # Даем 0.5 секунды на раскрытие панели на Mac
        time.sleep(0.5)

    
    @allure.step('Забрать отобразившийся текст ответа для проверки')
    def get_answer_text(self, answer_number):
        # Заменяем техническую кашу на красивый базовый метод поиска списка элементов
        panels = self.find_elements_present_with_wait(MainPageLocators.FAQ_PANELS, time=10)
        return panels[answer_number].text
    
    @allure.step('Нажать на кнопку "Заказать" на главной странице')     
    def click_order_button(self, button_locator):
        # 1. Ищем элемент, используя базовый метод ожидания появления в DOM
        element = self.find_element_with_wait(button_locator, time=10)
        
        # 2. Переиспользуем базовый нативный скролл
        self.scroll_to_element(element)
        
        # 3. Переиспользуем смещение экрана по пикселям
        self.scroll_by_pixels(0, -150)
        
        # 4. Небольшая пауза для Mac, чтобы координаты зафиксировались
        time.sleep(0.5)
        
        # 5. Кликаем по кнопке, которая теперь в полной безопасности
        self.click_element(button_locator, time=10)
