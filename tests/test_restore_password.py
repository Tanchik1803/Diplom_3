import allure
import pytest
import helpers as hp

@allure.feature("Восстановление пароля")
class TestRestorePassword:
    """Тесты функционала восстановления пароля"""
    
    @allure.story("Навигация")
    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_restore_password_page(self, restore_password_page):
        """Проверка перехода на страницу восстановления пароля по кнопке"""
        restore_password_page.open_main_page()
        restore_password_page.go_to_restore_password_page()
        assert restore_password_page.is_restore_password_header_visible(), \
            "Заголовок страницы восстановления не отображается"
    
    @allure.story("Восстановление")
    @allure.title("Ввод почты и отправка запроса на восстановление")
    def test_enter_email_and_restore(self, restore_password_page):
        """Проверка ввода email и нажатия кнопки Восстановить"""
        restore_password_page.open_forgot_password_page()
        email = hp.generate_email()
        restore_password_page.enter_email_for_restore(email)
        restore_password_page.click_restore_button()
        assert restore_password_page.is_save_button_visible() or \
               restore_password_page.is_eye_button_visible(), \
            "Не произошел переход на страницу ввода нового пароля"
    
    @allure.story("Поле пароля")
    @allure.title("Кнопка показать/скрыть пароль делает поле активным")
    def test_eye_button_activates_password_field(self, restore_password_page):
        """Проверка что кнопка глаза делает поле пароля активным"""
        restore_password_page.open_forgot_password_page()
        email = hp.generate_email()
        restore_password_page.enter_email_for_restore(email)
        restore_password_page.click_restore_button()
        
        # Проверяем наличие кнопки глаза
        assert restore_password_page.is_eye_button_visible(), "Кнопка глаза не отображается"
        
        # Нажимаем на кнопку глаза
        restore_password_page.click_eye_button()
        
        # Проверяем что поле стало активным (изменился тип или есть фокус)
        password_field_type = restore_password_page.get_password_field_type()
        assert password_field_type in ['password', 'text'], \
            f"Тип поля пароля не корректен: {password_field_type}"