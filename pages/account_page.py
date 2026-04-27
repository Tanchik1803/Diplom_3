import allure
from locators.user_locators import UserLocators as UL
from pages.base_page import BasePage
import urls

class AccountPage(BasePage):
    """Страница личного кабинета пользователя"""
    
    def open_account_page(self):
        """Открытие страницы личного кабинета"""
        self.open_page(urls.USER_PROFILE)
        return self
    
    @allure.step('Авторизация на странице')
    def login(self, email, password):
        """Авторизация пользователя"""
        self.open_page(urls.LOGIN_USER)
        self.enter_text(UL.EMAIL_INPUT, email)
        self.enter_text(UL.PASSWORD_INPUT, password)
        self.click_element(UL.LOGIN_BUTTON)
        return self
    
    @allure.step('Переход в "Личный кабинет"')
    def go_to_account(self):
        """Переход в личный кабинет"""
        self.click_element(UL.ACCOUNT_TAB)
        return self
    
    @allure.step('Переход в "Историю заказов"')
    def go_to_order_history(self):
        """Переход в историю заказов"""
        self.click_element(UL.ORDER_HISTORY_TAB)
        self.wait_for_page_load()  # Ждём полной загрузки страницы
        return self
    
    @allure.step('Проверить заголовок страницы профиля')
    def is_account_header_visible(self):
        """Проверка видимости заголовка страницы профиля"""
        return self.is_element_visible(UL.ACCOUNT_HEADER)
    
    @allure.step('Нажать кнопку "Выход"')
    def logout(self):
        """Выход из аккаунта"""
        self.click_element(UL.LOGOUT_BUTTON)
        return self
    
    @allure.step('Проверить появление формы входа после выхода')
    def is_login_form_visible_after_logout(self):
        """Проверка появления формы входа после выхода из аккаунта"""
        return self.is_element_visible(UL.LOGIN_PAGE_HEADER)
