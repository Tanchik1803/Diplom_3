import allure
from locators.order_locators import OrderLocators as OL
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
import time
import urls

class OrderPage(BasePage):
    """Страница ленты заказов"""
    
    def open_feed_page(self):
        """Открытие страницы ленты заказов"""
        self.open_page(urls.ORDER_LIST)
        return self
    
    @allure.step('Авторизация на странице')
    def login(self, email, password):
        """Авторизация пользователя"""
        self.open_page(urls.LOGIN_USER)
        self.enter_text(OL.EMAIL_INPUT, email)
        self.enter_text(OL.PASSWORD_INPUT, password)
        self.click_element(OL.LOGIN_BUTTON)
        # Ждём перехода на главную или появления элемента личного кабинета
        self.wait.until(EC.presence_of_element_located(OL.ACCOUNT_TAB))
        return self
    
    @allure.step('Переход на вкладку "Конструктор"')
    def go_to_constructor(self):
        """Переход на вкладку конструктора"""
        self.click_element(OL.CONSTRUCTOR_TAB)
        return self
    
    @allure.step('Переход на вкладку "Лента заказов"')
    def go_to_feed(self):
        """Переход на вкладку ленты заказов с ожиданием загрузки"""
        self.click_element_js(OL.FEED_TAB)
        self.wait_for_page_load()
        return self
    
    @allure.step('Переход в "Историю заказов"')
    def go_to_order_history(self):
        """Переход в историю заказов с проверкой загрузки"""
        self.click_element(OL.ORDER_HISTORY_LINK)
        # Ждём URL или видимости ключевого элемента страницы истории
        self.wait.until(EC.url_contains("/account/order-history"))
        # Ждём видимости первого элемента списка заказов
        self.wait_for_element_visible(OL.ORDER_HISTORY_ITEM)
        return self
    
    @allure.step('Переход в "Личный кабинет"')
    def go_to_account(self):
        """Переход в личный кабинет"""
        self.click_element(OL.ACCOUNT_TAB)
        WebDriverWait(self.driver, 10).until(EC.url_contains("/account"))
        return self
    
    @allure.step('Клик по заказу из списка')
    def click_order_from_list(self):
        """Клик по первому заказу из списка с ожиданием видимости"""
        self.wait_for_element_visible(OL.ORDER_HISTORY_ITEM)
        self.click_element(OL.ORDER_HISTORY_ITEM)
        return self
    
    @allure.step('Проверить открытие модального окна заказа')
    def is_order_details_modal_opened(self):
        """Проверка открытия модального окна с деталями заказа"""
        return self.is_element_visible(OL.ORDER_DETAILS_MODAL)
    
    @allure.step('Закрыть модальное окно заказа')
    def close_order_modal(self):
        """Закрытие модального окна заказа с проверкой и ожиданием"""
        if self.is_element_present(OL.CLOSE_ORDER_MODAL):
            self.force_close_modals()  # Используем улучшенный метод
        return self

    
    @allure.step('Получить номер заказа из истории')
    def get_order_number_from_history(self):
        """Получение номера заказа из истории"""
        return self.get_element_text(OL.ORDER_NUMBER_IN_HISTORY)
    
    @allure.step('Получить количество заказов за всё время')
    def get_orders_count_all_time(self):
        """Получение количества выполненных заказов за всё время"""
        text = self.get_element_text(OL.ORDERS_DONE_ALL_TIME)
        if text is None:
            print("Не удалось получить текст счётчика заказов за всё время")
            return "0"
        return text

    @allure.step('Получить количество заказов за сегодня')
    def get_orders_count_today(self):
        """Получение количества выполненных заказов за сегодня"""
        text = self.get_element_text(OL.ORDERS_DONE_TODAY)
        if text is None:
            print("Не удалось получить текст счётчика заказов за сегодня")
            return "0"
        return text

    
    @allure.step('Получить номер заказа из ленты')
    def get_order_number_from_feed(self):
        """Получение номера заказа из ленты в реальном времени"""
        return self.get_element_text(OL.ORDER_NUMBER_IN_FEED)
    
    @allure.step('Перетащить ингредиент в конструктор')
    def drag_ingredient_to_constructor(self):
        """Перетаскивание ингредиента в конструктор бургера"""
        self.drag_and_drop(OL.INGREDIENT_ITEM, OL.BURGER_CONSTRUCTOR)
        return self
    
    @allure.step('Нажать кнопку "Оформить заказ"')
    def click_order_button(self):
        """Нажатие на кнопку оформления заказа"""
        self.click_element(OL.ORDER_BUTTON)
        return self
    
    @allure.step('Проверить статус "Ваш заказ начали готовить"')
    def is_order_in_progress_visible(self):
        """Проверка появления статуса заказа в работе"""
        return self.is_element_visible(OL.ORDER_IN_PROGRESS)
    
    @allure.step('Получить номер заказа из модального окна')
    def get_order_number_from_modal(self):
        modal_locator = (By.CLASS_NAME, "Modal_orderBox__1xWdi")
        try:
            WebDriverWait(self.driver, 15).until(
                EC.visibility_of_element_located(modal_locator)
            )
            for _ in range(10):  # максимум 10 попыток
                number = self.get_element_text(OL.ORDER_NUMBER)
                if number and number != '9999':
                    return number
                time.sleep(1)  # пауза между попытками
        except TimeoutException:
            print("Модальное окно заказа не появилось в течение 15 секунд")
        return None
    
    