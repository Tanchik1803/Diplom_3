import pytest
import time
import allure
from typing import Any
from pages.burger_page import BurgerPage
from pages.order_page import OrderPage
from locators.order_locators import OrderLocators as OL
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestOrderFeed:
    """Тесты раздела «Лента заказов»"""

    @allure.feature("Лента заказов")
    @allure.story("Просмотр деталей заказа")
    @allure.title("Клик по заказу открывает модальное окно с деталями")
    def test_click_order_opens_details_modal(self, order_page: OrderPage, authorized_user: Any):
        email, password = authorized_user

        # Авторизация
        order_page.login(email, password)

        # Переход в ленту заказов
        order_page.go_to_feed()

        # Ожидание видимости хотя бы одного заказа
        WebDriverWait(order_page.driver, 20).until(
            EC.presence_of_element_located(OL.ORDER_HISTORY_ITEM)
        )

        # Клик по первому заказу в ленте
        order_page.click_order_from_list()


        # Проверка открытия модального окна
        assert order_page.is_order_details_modal_opened(), \
            "Модальное окно с деталями заказа не открылось"

        # Закрытие модального окна
        order_page.close_order_modal()


    @allure.feature("Лента заказов")
    @allure.story("Отображение заказов пользователя")
    @allure.title("Заказы из истории отображаются в ленте заказов")
    def test_user_orders_displayed_in_feed(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user: Any):
        email, password = authorized_user


        # Создание заказа
        burger_page.login(email, password)
        burger_page.wait_for_page_load()
        burger_page.add_ingredient_to_burger()
        burger_page.click_order_button()
        order_number = burger_page.get_order_number()
        burger_page.close_order_modal()

        # Переход в ленту и ожидание обновления
        order_page.go_to_feed()
        time.sleep(3)  # Даём время на обновление ленты

        # Поиск номера заказа в ленте
        feed_orders = order_page.find_elements(OL.ORDER_NUMBER_IN_FEED)
        order_numbers = [el.text for el in feed_orders if el.text.strip()]

        assert order_number in order_numbers, \
            f"Заказ {order_number} не найден в ленте заказов. Доступные: {order_numbers}"


    @allure.feature("Лента заказов")
    @allure.story("Счётчик выполненных заказов")
    @allure.title("Счётчик «Выполнено за всё время» увеличивается после заказа")
    def test_orders_count_all_time_increases(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user: Any):
        """Проверка: при создании заказа счётчик «Выполнено за всё время» увеличивается"""
        email, password = authorized_user
        
        # Авторизация
        burger_page.login(email, password)
        burger_page.wait_for_page_load()
        
        # Переходим в ленту заказов и получаем текущее значение счётчика
        burger_page.go_to_feed()
        initial_count = order_page.get_orders_count_all_time()
        
        # Возвращаемся в конструктор и создаём заказ
        burger_page.go_to_constructor()
        burger_page.add_ingredient_to_burger()
        burger_page.click_order_button()
        burger_page.get_order_number()
        burger_page.close_order_modal()
        
        # Снова переходим в ленту заказов
        burger_page.go_to_feed()
        
        # Ждём обновления счётчика (до 30 секунд)
        for _ in range(30):
            new_count = order_page.get_orders_count_all_time()
            if new_count != initial_count:
                break
            time.sleep(1)
        
        final_count = order_page.get_orders_count_all_time()
        
        assert final_count != initial_count, \
            f"Счётчик не изменился. Было: {initial_count}, стало: {final_count}"

        @allure.feature("Лента заказов")
        @allure.story("Счётчик выполненных заказов")
        @allure.title("Счётчик «Выполнено за сегодня» увеличивается после заказа")
        def test_orders_count_today_increases(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user: Any):
            """Проверка: при создании заказа счётчик «Выполнено за сегодня» увеличивается"""
            email, password = authorized_user
        
            # Авторизация
            burger_page.login(email, password)
            burger_page.wait_for_page_load()
        
            # Переходим в ленту заказов и получаем текущее значение счётчика
            burger_page.go_to_feed()
            initial_count = order_page.get_orders_count_today()
        
            # Возвращаемся в конструктор и создаём заказ
            burger_page.go_to_constructor()
            burger_page.add_ingredient_to_burger()
            burger_page.click_order_button()
            burger_page.get_order_number()
            burger_page.close_order_modal()
        
            # Снова переходим в ленту заказов
            burger_page.go_to_feed()
        
            # Ждём обновления счётчика (до 30 секунд)
            for _ in range(30):
                new_count = order_page.get_orders_count_today()
                if new_count != initial_count:
                    break
                time.sleep(1)
        
            final_count = order_page.get_orders_count_today()
        
            assert final_count != initial_count, \
                f"Счётчик за сегодня не изменился. Было: {initial_count}, стало: {final_count}"

        @allure.feature("Лента заказов")
        @allure.story("Статус заказа")
        @allure.title("Номер заказа появляется в разделе «В работе» после оформления")
        def test_order_number_appears_in_progress(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user: Any):
            """Проверка: после оформления заказа его номер появляется в разделе «В работе»"""
            email, password = authorized_user
        
            # Авторизация
            burger_page.login(email, password)
            burger_page.wait_for_page_load()
        
            # Создаём заказ
            burger_page.add_ingredient_to_burger()
            burger_page.click_order_button()
        
            # Получаем номер заказа из модального окна
            order_number = burger_page.get_order_number()
            assert order_number is not None, "Не удалось получить номер заказа"
        
            # Закрываем модальное окно
            burger_page.close_order_modal()
        
            # Переходим в ленту заказов
            burger_page.go_to_feed()
        
            # Ждём появления статуса «В работе» (до 60 секунд)
            order_in_progress = False
            for _ in range(60):
                if order_page.is_order_in_progress_visible():
                    order_in_progress = True
                    break
                time.sleep(1)
        
            assert order_in_progress, \
            f"Статус «Ваш заказ начали готовить» не появился в течение 60 секунд. Номер заказа: {order_number}"