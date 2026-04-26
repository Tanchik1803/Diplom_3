import allure
from locators.burger_locators import BurgerLocators as BL
from pages.base_page import BasePage
from locators.order_locators import OrderLocators as OL
import urls

class BurgerPage(BasePage):
    """Страница конструктора бургеров"""
    
    def open_main_page(self):
        """Открытие главной страницы"""
        self.open_page(urls.BASE_URL)
        return self
    
    @allure.step('Авторизация на странице')
    def login(self, email, password):
        """Авторизация пользователя"""
        self.open_page(urls.LOGIN_USER)
        self.enter_text(BL.EMAIL_INPUT, email)
        self.enter_text(BL.PASSWORD_INPUT, password)
        self.click_element(BL.LOGIN_BUTTON)
        return self
    
    @allure.step('Переход на вкладку "Конструктор"')
    def go_to_constructor(self):
        """Переход на вкладку конструктора"""
        self.click_element(BL.CONSTRUCTOR_TAB)
        return self
    
    @allure.step('Переход на вкладку "Лента заказов"')
    def go_to_feed(self):
        """Переход на вкладку ленты заказов"""
        self.click_element_js(BL.FEED_TAB)
        return self
    
    @allure.step('Клик по ингредиенту')
    def click_ingredient(self):
        """Клик по первому ингредиенту"""
        self.click_element(BL.INGREDIENT_ITEM)
        return self
    
    @allure.step('Проверка открытия модального окна ингредиента')
    def is_ingredient_modal_opened(self):
        """Проверка открытия модального окна с деталями ингредиента"""
        return self.is_element_visible(BL.INGREDIENT_MODAL)
    
    @allure.step('Закрытие модального окна ингредиента')
    def close_ingredient_modal(self):
        """Закрытие модального окна ингредиента"""
        self.click_element(BL.CLOSE_INGREDIENT_MODAL)
        return self
    
    @allure.step('Получить счетчик ингредиента')
    def get_ingredient_counter(self):
        """Получение значения счетчика ингредиента"""
        try:
            counter_text = self.get_element_text(BL.INGREDIENT_COUNTER)
            return int(counter_text)
        except:
            return 0
    
    @allure.step('Добавить ингредиент в конструктор')
    def add_ingredient_to_burger(self):
        """Добавление ингредиента в конструктор бургера"""
        self.drag_and_drop(BL.INGREDIENT_ITEM, BL.BURGER_CONSTRUCTOR)
        return self
    
    @allure.step('Проверить увеличение счетчика ингредиента')
    def check_counter_increased(self, initial_counter):
        """Проверка увеличения счетчика ингредиента"""
        current_counter = self.get_ingredient_counter()
        return current_counter > initial_counter
    
    @allure.step('Нажать кнопку "Оформить заказ"')
    def click_order_button(self):
        """Нажатие на кнопку оформления заказа"""
        self.click_element(BL.ORDER_BUTTON)
        return self
    
    @allure.step('Проверить появление модального окна заказа')
    def is_order_modal_opened(self):
        """Проверка появления модального окна с подтверждением заказа"""
        return self.is_element_visible(BL.ORDER_MODAL)
    
    @allure.step('Получить номер заказа')
    def get_order_number(self):
        """Получение номера оформленного заказа"""
        return self.get_element_text(BL.ORDER_NUMBER)
    
    @allure.step('Закрыть модальное окно заказа')
    def close_order_modal(self):
        """Закрытие модального окна заказа"""
        self.click_element(BL.CLOSE_ORDER_MODAL)
        return self
    
    @allure.step('Проверить заголовок главной страницы')
    def is_main_page_header_visible(self):
        """Проверка видимости заголовка главной страницы"""
        return self.is_element_visible(BL.PAGE_HEADER)
    
    def click_order_from_list(self):
        """Клик по первому заказу из списка с ожиданием видимости"""
        self.wait_for_element_visible(OL.ORDER_HISTORY_ITEM)
        self.click_element(OL.ORDER_HISTORY_ITEM)
        return self

    def close_order_modal(self):
        """Закрытие модального окна заказа с проверкой и ожиданием"""
        if self.is_element_present(OL.CLOSE_ORDER_MODAL):
            self.force_close_modals()  # Используем улучшенный метод
        return self
