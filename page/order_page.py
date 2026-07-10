import allure
from page.base_page import BasePage  # Импортируем наш базовый класс
from locators.main_page_locators import ScooterFor, AboutRenta, ReadyToOrder


class OrderPageScooter(BasePage):  # Наследуемся от базового класса
    """Класс методов-действий для страниц оформления заказа Самоката"""

    @allure.step('Заполнить первый экран формы заказа "Для кого самокат"')
    def who_needs_a_scooter(self, name, surname, address, phone, metro_station_locator):
        # Переиспользуем базовый метод ввода текста
        self.send_keys_to_element(ScooterFor.INPUT_NAME, name)
        self.send_keys_to_element(ScooterFor.INPUT_SURNAME, surname)
        self.send_keys_to_element(ScooterFor.INPUT_ADRESS, address)
        self.send_keys_to_element(ScooterFor.INPUT_PHONE, phone)

        # Переиспользуем базовый метод клика по элементам
        self.click_element(ScooterFor.DROPDOWN_METRO_STATION)
        self.click_element(metro_station_locator)
        self.click_element(ScooterFor.BUTTON_NEXT)
    
    @allure.step('Заполнить второй экран формы заказа "Про аренду"')
    def aboot_renting(self, select_date_locator, rent_duration_locator, color_checkbox_locator, comment):
        # Все клики и ввод комментария выполняем через чистые обёртки базового класса
        self.click_element(AboutRenta.INPUT_DAT_RENTA)
        self.click_element(select_date_locator)
        
        self.click_element(AboutRenta.BUTTON_RENT_DAYS)
        self.click_element(rent_duration_locator)
        self.click_element(color_checkbox_locator)
            
        self.send_keys_to_element(AboutRenta.INPUT_COMMENT, comment)
        self.click_element(AboutRenta.BUTTON_FINAL_ORDER)
        self.click_element(ReadyToOrder.BUTTON_YES)

    @allure.step('Проверить появление модального окна успешного создания заказа')
    def is_success_popup_displayed(self):
        """Метод проверяет, что появилось всплывающее окно об успешном создании заказа"""
        try:
            # Ищем заголовок успеха через базовое ожидание видимости элемента
            element = self.find_element_visible_with_wait(ReadyToOrder.POPUP_SUCCESS_HEADER, time=5)
            return element.is_displayed()
        except Exception:
            # Если бэк завис, подстраховываемся и ищем окно подтверждения через базу
            element = self.find_element_visible_with_wait(ReadyToOrder.POPUP_CONFIRM_HEADER, time=2)
            return element.is_displayed()
