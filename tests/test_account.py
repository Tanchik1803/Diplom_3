import allure
import pytest

@allure.feature("Личный кабинет")
class TestAccount:
    """Тесты функционала личного кабинета"""
    
    @allure.story("Навигация")
    @allure.title("Переход в Личный кабинет")
    def test_go_to_account(self, account_page, authorized_user):
        """Проверка перехода в личный кабинет"""
        email, password = authorized_user
        account_page.login(email, password)
        account_page.go_to_account()
        assert account_page.is_account_header_visible(), "Заголовок профиля не отображается"
    
    @allure.story("Навигация")
    @allure.title("Переход в Историю заказов")
    def test_go_to_order_history(self, account_page, authorized_user):
        """Проверка перехода в историю заказов"""
        email, password = authorized_user
        account_page.login(email, password)
        account_page.go_to_account()
        account_page.go_to_order_history()
        assert "order-history" in account_page.get_current_url(), \
            "Не произошел переход на страницу истории заказов"
    
    @allure.story("Выход из аккаунта")
    @allure.title("Выход из личного кабинета")
    def test_logout_from_account(self, account_page, authorized_user):
        """Проверка выхода из аккаунта"""
        email, password = authorized_user
        account_page.login(email, password)
        account_page.go_to_account()
        account_page.logout()
        assert account_page.is_login_form_visible_after_logout(), \
            "Форма входа не отображается после выхода"