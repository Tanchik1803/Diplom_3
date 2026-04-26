import allure
import pytest

@allure.feature("Конструктор бургеров")
class TestBurgerConstructor:
    """Тесты основного функционала конструктора бургеров"""
    
    @allure.story("Навигация")
    @allure.title("Переход на вкладку Конструктор")
    def test_go_to_constructor_tab(self, burger_page):
        """Проверка перехода на вкладку Конструктор"""
        burger_page.open_main_page()
        burger_page.go_to_constructor()
        assert burger_page.is_main_page_header_visible(), "Заголовок конструктора не отображается"
    
    @allure.story("Навигация")
    @allure.title("Переход на вкладку Лента заказов")
    def test_go_to_feed_tab(self, burger_page):
        """Проверка перехода на вкладку Лента заказов"""
        burger_page.open_main_page()
        burger_page.go_to_feed()
        assert "feed" in burger_page.get_current_url(), "Не произошел переход на страницу ленты заказов"
    
    @allure.story("Ингредиенты")
    @allure.title("Открытие карточки ингредиента")
    def test_open_ingredient_card(self, burger_page):
        """Проверка открытия модального окна с деталями ингредиента"""
        burger_page.open_main_page()
        burger_page.click_ingredient()
        assert burger_page.is_ingredient_modal_opened(), "Модальное окно ингредиента не открылось"
    
    @allure.story("Ингредиенты")
    @allure.title("Закрытие карточки ингредиента")
    def test_close_ingredient_card(self, burger_page):
        """Проверка закрытия модального окна ингредиента"""
        burger_page.open_main_page()
        burger_page.click_ingredient()
        burger_page.close_ingredient_modal()
        assert burger_page.is_main_page_header_visible(), "Модальное окно не закрылось"
    
    @allure.story("Заказ")
    @allure.title("Увеличение счетчика ингредиента при добавлении")
    def test_ingredient_counter_increases(self, burger_page):
        """Проверка увеличения счетчика ингредиента при добавлении в заказ"""
        burger_page.open_main_page()
        initial_counter = burger_page.get_ingredient_counter()
        burger_page.add_ingredient_to_burger()
        assert burger_page.check_counter_increased(initial_counter), "Счетчик ингредиента не увеличился"
    
    @allure.story("Заказ")
    @allure.title("Оформление заказа авторизованным пользователем")
    def test_make_order_authorized_user(self, burger_page, authorized_user):
        """Проверка оформления заказа авторизованным пользователем"""
        email, password = authorized_user
        burger_page.login(email, password)
        burger_page.open_main_page()
        burger_page.add_ingredient_to_burger()
        burger_page.click_order_button()
        assert burger_page.is_order_modal_opened(), "Модальное окно заказа не появилось"
        order_number = burger_page.get_order_number()
        assert order_number and order_number != '9999', "Номер заказа не корректен"
        burger_page.close_order_modal()