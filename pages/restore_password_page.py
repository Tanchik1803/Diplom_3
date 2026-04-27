import allure
from locators.restore_password_locators import RestorePaswordLocators as PL
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import urls

class RestorePasswordPage(BasePage):
    """Страница восстановления пароля"""
    
    def open_main_page(self):
        self.open_page(urls.BASE_URL)
        # Ждём видимости заголовка главной страницы
        self.wait.until(EC.visibility_of_element_located(PL.MAIN_PAGE_HEADER))
        return self

    def open_forgot_password_page(self):
        """Открытие страницы восстановления пароля"""
        self.open_page(urls.FORGOT_PASSWORD)
        # Ждём видимости заголовка
        self.wait.until(EC.visibility_of_element_located(PL.FORGOT_PASSWORD_HEADER))
        return self
    
    @allure.step('Переход на страницу восстановления пароля')
    def go_to_restore_password_page(self):
        """Переход на страницу восстановления пароля по ссылке"""
        self.click_element(PL.FORGOT_PASSWORD_LINK)
        return self
    
    @allure.step('Ввести email для восстановления пароля')
    def enter_email_for_restore(self, email):
        """Ввод email для восстановления пароля"""
        self.enter_text(PL.EMAIL_FIELD, email)
        return self
    
    @allure.step('Нажать кнопку "Восстановить"')
    def click_restore_button(self):
        """Нажатие на кнопку восстановления пароля"""
        self.click_element(PL.RESTORE_BUTTON)
        return self
    
    @allure.step('Проверить наличие кнопки "Сохранить"')
    def is_save_button_visible(self):
        """Проверка видимости кнопки сохранения нового пароля"""
        return self.is_element_visible(PL.SAVE_BUTTON)
    
    @allure.step('Проверить видимость кнопки "глаз"')
    def is_eye_button_visible(self):
        """Проверка видимости кнопки показа/скрытия пароля"""
        try:
            element = self.wait.until(EC.visibility_of_element_located(PL.PASSWORD_EYE_BUTTON))
            return element.is_displayed()
        except:
            return False

    
    @allure.step('Нажать кнопку "глаз" для показа/скрытия пароля')
    def click_eye_button(self):
        """Нажатие на кнопку показа/скрытия пароля"""
        # Прокрутка к элементу
        self.scroll_to_element(PL.PASSWORD_EYE_BUTTON)
        # Ожидание кликабельности
        self.click_element(PL.PASSWORD_EYE_BUTTON)
        return self
    @allure.step('Проверить тип поля пароля')
    def get_password_field_type(self):
        """Получение типа поля пароля (password/text)"""
        return self.get_element_attribute(PL.PASSWORD_INPUT_DISPLAY, 'type')
    
    @allure.step('Проверить заголовок страницы восстановления')
    def is_restore_password_header_visible(self):
        """Проверка видимости заголовка страницы восстановления пароля"""
        return self.is_element_visible(PL.FORGOT_PASSWORD_HEADER)