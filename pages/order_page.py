import allure
from locators.order_locators import OrderLocators as OL
from pages.base_page import BasePage
import urls

class OrderPage(BasePage):

    """Страница ленты заказов"""
    
    def open_feed_page(self):
        self.open_page(urls.ORDER_LIST)
        return self
    
    @allure.step('Авторизация')
    def login(self, email, password):
        self.open_page(urls.LOGIN_USER)
        self.enter_text(OL.EMAIL_INPUT, email)
        self.enter_text(OL.PASSWORD_INPUT, password)
        self.click_element(OL.LOGIN_BUTTON)
        # Используем метод базового класса для ожидания
        self.wait_for_element_present(OL.ACCOUNT_TAB)
        return self
    
    @allure.step('Переход на вкладку "Конструктор"')
    def go_to_constructor(self):
        self.click_element(OL.CONSTRUCTOR_TAB)
        return self
    
    @allure.step('Переход на вкладку "Лента заказов"')
    def go_to_feed(self):
        self.click_element(OL.FEED_TAB)
        self.wait_for_page_load()
        return self
    
    @allure.step('Переход в "Историю заказов"')
    def go_to_order_history(self):
        """Переход в историю заказов"""
        self.click_element(OL.ORDER_HISTORY_LINK)
        self.wait_for_page_load()  # Ждём полной загрузки страницы
        return self

    
    @allure.step('Переход в "Личный кабинет"')
    def go_to_account(self):
        """Переход в личный кабинет"""
        self.click_element(OL.ACCOUNT_TAB)
        return self


    @allure.step('Клик по заказу из списка')
    def click_order_from_list(self):
        self.wait_for_element_visible(OL.ORDER_HISTORY_ITEM)
        self.click_element(OL.ORDER_HISTORY_ITEM)
        return self
    
    @allure.step('Проверить открытие модального окна заказа')
    def is_order_details_modal_opened(self):
        return self.is_element_visible(OL.ORDER_DETAILS_MODAL)
    
    @allure.step('Закрыть модальное окно заказа')
    def close_order_modal(self):
        self.force_close_modals()
        return self
    

    @allure.step('Клик кнопки «История заказов»')
    def click_history_order(self):
        self.wait_clickable_element(OL.ORDER_HISTORY_LINK)
        self.click_element(OL.ORDER_HISTORY_LINK)

    
    @allure.step('Получить номер заказа из истории')
    def get_order_number_from_history(self):
        self.wait_for_element_clickable(OL.ORDER_NUMBER_IN_HISTORY)
        return self.get_element_text(OL.ORDER_NUMBER_IN_HISTORY)

    @allure.step('Получить номер заказа из ленты')
    def get_order_number_from_feed(self):
        self.wait_for_element_clickable(OL.ORDER_NUMBER_FEED)
        return self.get_element_text(OL.ORDER_NUMBER_FEED)
    
    
    @allure.step('Получить количество заказов за всё время')
    def get_orders_count_all_time(self):
        return self.get_element_text(OL.ORDERS_DONE_ALL_TIME) or "0"

    @allure.step('Получить количество заказов за сегодня')
    def get_orders_count_today(self):
        return self.get_element_text(OL.ORDERS_DONE_TODAY) or "0"
    
    
    @allure.step('Проверить статус "В работе"')
    def is_order_in_progress_visible(self):
        return self.is_element_visible(OL.ORDER_IN_PROGRESS)
    
    @allure.step('Дождаться изменения счетчика заказов')
    def wait_for_counter_change(self, locator, initial_value, timeout=30):
        """Универсальный метод ожидания изменения счетчика"""
        self.wait_for_text_change(locator, initial_value, timeout=timeout)
        return self.get_element_text(locator)