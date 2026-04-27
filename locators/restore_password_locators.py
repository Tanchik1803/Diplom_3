from selenium.webdriver.common.by import By

class RestorePaswordLocators:
    """Локаторы страниц пользователя (восстановление пароля)"""
    
    # Авторизация
    MAIN_PAGE_HEADER = (By.XPATH, './/p[contains(text(),"Конструктор")]')

    # Восстановление пароля
    FORGOT_PASSWORD_LINK = (By.XPATH, '//a[text()="Восстановить пароль"]')
    EMAIL_FIELD = (By.XPATH, '//input[@name="name"]')
    RESTORE_BUTTON = (By.XPATH, '//button[text()="Восстановить"]')
    SAVE_BUTTON = (By.XPATH, '//button[text()="Сохранить"]')
    
    # Поле пароля
    PASSWORD_EYE_BUTTON = (By.XPATH, '//div[@class="input__icon input__icon-action"]/*[local-name() = "svg"]')
    PASSWORD_INPUT_DISPLAY = (By.XPATH, '//input[@type="password" or @type="text"]')

    # Заголовки
    FORGOT_PASSWORD_HEADER =  (By.XPATH, './/h2[text()="Восстановление пароля"]')