import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

import urls
import helpers as hp
from pages.burger_page import BurgerPage
from pages.order_page import OrderPage
from pages.account_page import AccountPage
from pages.restore_password_page import RestorePasswordPage

@pytest.fixture(scope="function", params=['chrome', 'firefox'])
def driver(request):
    """Фикстура для инициализации драйвера браузера"""
    browser_name = request.param
    
    if browser_name == 'chrome':
        options = ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        browser = webdriver.Chrome(options=options)
    elif browser_name == 'firefox':
        options = FirefoxOptions()
        options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        browser = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Неподдерживаемый браузер: {browser_name}")
    
    browser.implicitly_wait(10)
    browser.maximize_window()
    
    yield browser
    
    browser.quit()

@pytest.fixture
def burger_page(driver):
    """Фикстура для страницы конструктора бургеров"""
    return BurgerPage(driver)

@pytest.fixture
def order_page(driver):
    """Фикстура для страницы ленты заказов"""
    return OrderPage(driver)

@pytest.fixture
def account_page(driver):
    """Фикстура для страницы личного кабинета"""
    return AccountPage(driver)

@pytest.fixture
def restore_password_page(driver):
    """Фикстура для страницы восстановления пароля"""
    return RestorePasswordPage(driver)

@pytest.fixture(scope="function")
def create_new_user():
    """Фикстура для создания нового пользователя через API"""
    email = hp.generate_email()
    password = hp.generate_password()
    name = hp.generate_random_string(4)
    
    data = {
        "email": email,
        "password": password,
        "name": name
    }
    
    response = requests.post(url=urls.REGISTER_USER, data=data)
    response_json = response.json()
    
    yield email, password
    
    # Удаление пользователя после теста
    if response.status_code == 200:
        access_token = response_json.get("accessToken")
        if access_token:
            requests.delete(
                url=urls.USER_AUTH,
                headers={"Authorization": access_token}
            )

@pytest.fixture(scope="function")
def authorized_user(create_new_user):
    """Фикстура для авторизованного пользователя"""
    return create_new_user

@pytest.fixture(autouse=True)
def cleanup(driver):
    yield
    driver.delete_all_cookies()
    driver.execute_script("localStorage.clear();")