from selenium.webdriver.common.by import By

class UserLocators:
    """Локаторы страниц пользователя (авторизация, профиль)"""
    
    # Авторизация
    EMAIL_INPUT = (By.XPATH, '//input[@name="name" or @type="email"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@name="Пароль" or @type="password"]')
    LOGIN_BUTTON = (By.XPATH, './/button[contains(text(), "Войти")]')
    LOGIN_PAGE_HEADER = (By.XPATH, '//h2[text()="Вход"]')
    
    # Навигация
    ACCOUNT_TAB = (By.XPATH, '//p[text() = "Личный Кабинет"]')
    ORDER_HISTORY_TAB = (By.XPATH, '//a[text() = "История заказов"]')
    LOGOUT_BUTTON = (By.XPATH, '//button[text() = "Выход"]')
    
    # Заголовки
    ACCOUNT_HEADER = (By.XPATH, '//p[text() = "Личный Кабинет"]')
    