import allure
from pages.burger_page import BurgerPage
from pages.order_page import OrderPage

class TestOrderFeed:
    """Тесты раздела «Лента заказов»"""

    @allure.feature("Лента заказов")
    @allure.story("Просмотр деталей заказа")
    @allure.title("Клик по заказу открывает модальное окно с деталями")
    def test_click_order_opens_details_modal(self, order_page: OrderPage, authorized_user):
        email, password = authorized_user

        order_page.login(email, password)
        order_page.go_to_feed()
        order_page.click_order_from_list()

        assert order_page.is_order_details_modal_opened(), "Модальное окно не открылось"
        order_page.close_order_modal()

    @allure.feature("Лента заказов")
    @allure.story("Отображение заказов пользователя")
    @allure.title("Заказы из истории отображаются в ленте заказов")
    def test_user_orders_displayed_in_feed(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user):
        email, password = authorized_user

        # Создание заказа
        burger_page.login(email, password)
        burger_page.add_ingredient_to_burger()
        burger_page.click_order_button()
        burger_page.wait_until_message_visible
        assert burger_page.is_order_modal_opened(), "Модальное окно заказа не появилось"
        burger_page.incorrect_number_invisible
        burger_page.close_order_modal()

        # Переходим в личный кабинет
        order_page.go_to_account()
        order_page.go_to_order_history()
        order_number_history = order_page.get_order_number_from_history()
        
        # Переход в ленту и проверка
        order_page.go_to_feed()
        order_number_feed = order_page.get_order_number_from_feed()
        assert order_number_feed in order_number_history


    @allure.feature("Лента заказов")
    @allure.story("Счётчик выполненных заказов")
    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после заказа")
    def test_orders_count_today_increases(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user):
        email, password = authorized_user
        
        # Авторизация
        burger_page.login(email, password)

        # Переход в ленту и подсчет
        order_page.go_to_feed()
        order_today = int(order_page.get_orders_count_today())
        # Создание заказа
        burger_page.go_to_constructor()
        burger_page.add_ingredient_to_burger()
        burger_page.click_order_button()
        burger_page.close_order_modal()

        # Переход в ленту и проверка
        order_page.go_to_feed()
        assert order_today + 1 == int(order_page.get_orders_count_today()), "Счётчик не изменился"

    @allure.feature("Лента заказов")
    @allure.story("Счётчик выполненных заказов")
    @allure.title("Счётчик «Выполнено за всё время» увеличивается")
    def test_orders_count_all_time_increases(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user):
        email, password = authorized_user
        
        # Авторизация
        burger_page.login(email, password)
        burger_page.go_to_feed()
        # Переход в ленту и подсчет
        initial_count = int(order_page.get_orders_count_all_time())
        
        # Создание заказа
        burger_page.go_to_constructor()
        burger_page.add_ingredient_to_burger()
        burger_page.click_order_button()
        burger_page.close_order_modal()
        
        # Переход в ленту и проверка
        burger_page.go_to_feed()
        
        assert initial_count + 1 == int(order_page.get_orders_count_all_time()), "Счётчик не изменился"

    @allure.feature("Лента заказов")
    @allure.story("Статус заказа")
    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_number_appears_in_progress(self, burger_page: BurgerPage, order_page: OrderPage, authorized_user):
        email, password = authorized_user
        
        burger_page.login(email, password)
        burger_page.add_ingredient_to_burger()
        burger_page.click_order_button()
        order_number = burger_page.get_order_number()
        burger_page.close_order_modal()
        
        burger_page.go_to_feed()
        
        # Ожидание статуса вынесено в метод страницы (можно добавить аналог wait_for_text_change)
        assert order_page.is_order_in_progress_visible(), \
            f"Статус «В работе» не появился. Заказ: {order_number}"