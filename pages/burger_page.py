import allure
from locators.burger_locators import BurgerLocators as BL
from pages.base_page import BasePage
import urls

class BurgerPage(BasePage):
    """Страница конструктора бургеров"""
    
    def open_main_page(self):
        self.open_page(urls.BASE_URL)
        return self
    
    @allure.step('Авторизация')
    def login(self, email, password):
        self.open_page(urls.LOGIN_USER)
        self.enter_text(BL.EMAIL_INPUT, email)
        self.enter_text(BL.PASSWORD_INPUT, password)
        self.click_element(BL.LOGIN_BUTTON)
        # Ожидаем перехода на главную
        self.wait_for_element_visible(BL.PAGE_HEADER)
        return self
    
    @allure.step('Переход на вкладку "Конструктор"')
    def go_to_constructor(self):
        self.click_element(BL.CONSTRUCTOR_TAB)
        self.wait_for_element_visible(BL.PAGE_HEADER)
        return self
    
    @allure.step('Переход на вкладку "Лента заказов"')
    def go_to_feed(self):
        self.click_element(BL.FEED_TAB)
        # Ожидаем URL или элемента ленты
        self.wait.until(lambda d: "/feed" in d.current_url)
        return self
    
    @allure.step('Клик по ингредиенту')
    def click_ingredient(self):
        self.click_element(BL.INGREDIENT_ITEM)
        return self
    
    @allure.step('Проверка открытия модального окна ингредиента')
    def is_ingredient_modal_opened(self):
        return self.is_element_visible(BL.INGREDIENT_MODAL)
    
    @allure.step('Закрытие модального окна ингредиента')
    def close_ingredient_modal(self):
        self.wait_for_element_visible(BL.CLOSE_INGREDIENT_MODAL, timeout=10)
        self.click_element(BL.CLOSE_INGREDIENT_MODAL)
        self.wait_for_element_invisible(BL.INGREDIENT_MODAL, timeout=10)
        return self
    

    @allure.step("Ожидаем появление сообщения в модальном окне")
    def wait_until_message_visible(self):
        self.wait_for_element_visible(BL.MODAL_MESSAGE_ORDER)

    @allure.step("Проверяем, что номер заказа не 9999")
    def incorrect_number_invisible(self):
        self.wait_for_element_invisible(BL.INCORRECT_NUMBER)

    @allure.step('Проверить появление окна заказа')
    def check_message(self):
        return self.element_is_displaying(BL.MODAL_MESSAGE_ORDER)    
    
    @allure.step('Получить счетчик ингредиента')
    def get_ingredient_counter(self):
        text = self.get_element_text(BL.INGREDIENT_COUNTER)
        return int(text) if text and text.isdigit() else 0
    
    @allure.step('Добавить ингредиент в конструктор')
    def add_ingredient_to_burger(self):
        self.drag_and_drop(BL.INGREDIENT_ITEM, BL.BURGER_CONSTRUCTOR)
        return self
    
    @allure.step('Проверить увеличение счетчика')
    def check_counter_increased(self, initial_counter):
        current_counter = self.get_ingredient_counter()
        return current_counter > initial_counter
    
    @allure.step('Оформить заказ')
    def click_order_button(self):
        self.click_element(BL.ORDER_BUTTON)
        return self
    
    @allure.step('Проверить появление модального окна заказа')
    def is_order_modal_opened(self):
        return self.is_element_visible(BL.ORDER_MODAL)
    
    @allure.step('Получить номер заказа')
    def get_order_number(self):
        # Используем ожидание появления номера
        return self.get_element_text(BL.ORDER_NUMBER_MODAL)
    
    def close_order_modal(self):
        """Закрытие модального окна заказа с проверкой и ожиданием"""
        self.force_close_modals()  # Используем улучшенный метод
        return self
    
    @allure.step('Проверить заголовок главной страницы')
    def is_main_page_header_visible(self):
        return self.is_element_visible(BL.PAGE_HEADER)