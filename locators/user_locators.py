from selenium.webdriver.common.by import By

class UserLocators:
    """Локаторы страниц пользователя (авторизация, профиль, восстановление пароля)"""
    
    # Авторизация
    EMAIL_INPUT = (By.XPATH, '//input[@name="name" or @type="email"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@name="Пароль" or @type="password"]')
    LOGIN_BUTTON = (By.XPATH, './/button[contains(text(), "Войти")]')
    LOGIN_PAGE_HEADER = (By.XPATH, '//h2[text()="Вход"]')
    MAIN_PAGE_HEADER = (By.XPATH, './/h1[text()="Соберите бургер"]')
    
    # Навигация
    ACCOUNT_TAB = (By.XPATH, '//a[@href="/account" and contains(@class, "AppHeader_header__link")]')
    ORDER_HISTORY_TAB = (By.XPATH, './/*[@href="/account/order-history"]')
    LOGOUT_BUTTON = (By.XPATH, '//button[contains(@class, "Account_button__14Yp3") and contains(text(), "Выход")]')
    
    # Восстановление пароля
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Забыли пароль') or contains(text(), 'Восстановить пароль')]")
    EMAIL_FIELD = (By.XPATH, './/*[@class="text input__textfield text_type_main-default"]')
    RESTORE_BUTTON = (By.XPATH, '//*[@id="root"]/div/main/div/form/button')
    SAVE_BUTTON = (By.XPATH, '//button[text()="Сохранить"]')
    
    # Поле пароля
    PASSWORD_FIELD = (By.XPATH,'//div[@class="input pr-6 pl-6 input_type_password input_size_default"]')
    PASSWORD_EYE_BUTTON = (By.XPATH,'.//*[@class="input__icon input__icon-action"]')
    PASSWORD_INPUT_DISPLAY = (By.XPATH, '//input[@type="password" or @type="text"]')
    
    # Заголовки
    ACCOUNT_HEADER = (By.XPATH, '//p[text() = "Личный Кабинет"]')
    FORGOT_PASSWORD_HEADER =  (By.XPATH, './/h2[text()="Восстановление пароля"]')