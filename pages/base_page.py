import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from locators.order_locators import OrderLocators as OL
from selenium.webdriver.common.by import By
import time

class BasePage:
    """Базовый класс для всех страниц"""
    
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
    
    @allure.step('Открыть страницу {url}')
    def open_page(self, url):
        """Открытие страницы по URL"""
        self.driver.get(url)
        return self
    
    @allure.step('Ожидать загрузки страницы')
    def wait_for_page_load(self):
        """Ожидание полной загрузки страницы"""
        self.wait.until(lambda driver: driver.execute_script('return document.readyState') == 'complete')
        return self
    
    
    @allure.step('Ожидать видимости элемента {locator} с таймаутом {timeout} сек')
    def wait_for_element_visible(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Ожидать кликабельности элемента {locator} с таймаутом {timeout} сек')
    def wait_for_element_to_be_clickable(self, locator, timeout=15):
        """Ожидание, пока элемент станет кликабельным"""
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )


    @allure.step('Ожидать присутствия элемента {locator} с таймаутом {timeout} сек')
    def wait_for_element_present(self, locator, timeout=30):
        return self.wait.until(EC.presence_of_element_located(locator))



    @allure.step('Проверить отсутствие модального окна')
    def is_modal_closed(self):
        """Проверка закрытия модального окна"""
        try:
            return self.wait.until(
                EC.invisibility_of_element_located((By.CLASS_NAME, "Modal_modal_overlay__x2ZCr"))
            )
        except:
            return True

    @allure.step('Принудительно закрыть все модальные окна')
    def force_close_modals(self):
        """Принудительное закрытие модальных окон через JS"""
        try:
            self.driver.execute_script('''
                const modals = document.querySelectorAll('.Modal_modal_overlay__x2ZCr, .Modal_modal__close_modified');
                modals.forEach(modal => {
                    if (modal.style.display !== 'none' && modal.offsetParent !== null) {
                        modal.click();
                    }
                });
            ''')
            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located((By.CLASS_NAME, "Modal_modal_overlay__x2ZCr"))
            )
        except Exception as e:
            print(f"Ошибка при закрытии модальных окон: {e}")
        return self




    @allure.step('Найти элемент {locator}')
    def find_element(self, locator):
        """Поиск элемента на странице"""
        return self.driver.find_element(*locator)
    
    @allure.step('Найти элементы {locator}')
    def find_elements(self, locator):
        """Поиск всех элементов на странице"""
        return self.driver.find_elements(*locator)
    
    @allure.step('Кликнуть на элемент {locator}')
    def click_element(self, locator):
        self.close_modal_if_present()

        # Прокручиваем к элементу
        self.scroll_to_element(locator)

        # Ждём кликабельности элемента
        element = self.wait_for_element_to_be_clickable(locator, timeout=self.timeout)

        # Пытаемся кликнуть напрямую
        try:
            element.click()
        except ElementClickInterceptedException:
            # Если не получилось — кликаем через JS
            self.driver.execute_script("arguments[0].click();", element)

        return self


    
    @allure.step('Кликнуть на элемент через JavaScript {locator}')
    def click_element_js(self, locator):
        """Клик по элементу через JavaScript"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
        return self
    
    @allure.step('Ввести текст в поле {locator}')
    def enter_text(self, locator, text):
        """Ввод текста в поле"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
        return self
    
    @allure.step('Получить текст элемента {locator}')
    def get_element_text(self, locator):
        try:
            element = self.wait_for_element_visible(locator)
            return element.text
        except TimeoutException:
            print(f"Элемент {locator} не найден в течение {self.timeout} сек")
            return None
        except NoSuchElementException:
            print(f"Элемент {locator} отсутствует на странице")
            return None

    @allure.step('Получить атрибут элемента {locator}')
    def get_element_attribute(self, locator, attribute):
        """Получение атрибута элемента"""
        element = self.find_element(locator)
        return element.get_attribute(attribute)
    
    @allure.step('Получить текущий URL')
    def get_current_url(self):
        """Получение текущего URL"""
        return self.driver.current_url
    
    @allure.step('Проверить видимость элемента {locator}')
    def is_element_visible(self, locator):
        """Проверка видимости элемента"""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except:
            return False
    
    @allure.step('Проверить наличие элемента {locator}')
    def is_element_present(self, locator):
        """Проверка наличия элемента на странице"""
        try:
            self.find_element(locator)
            return True
        except:
            return False
    
    @allure.step('Прокрутить к элементу {locator} и центрировать')
    def scroll_to_element(self, locator):
        """Прокрутка страницы к элементу с центрированием"""
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
            element
        )
        return self

    
    @allure.step('Drag and Drop: {from_locator} -> {to_locator}')
    def drag_and_drop(self, from_locator, to_locator):
        """Перетаскивание элемента"""
        source = self.find_element(from_locator)
        target = self.find_element(to_locator)
        ActionChains(self.driver).drag_and_drop(source, target).perform()
        return self
    
    @allure.step('Получить текущий заголовок страницы')
    def get_page_title(self):
        """Получение заголовка страницы"""
        return self.driver.title
    

    def close_modal_if_present(self):
        """Закрывает модальное окно, если оно открыто"""
        try:
            modal_overlay = self.wait_for_element_to_be_clickable(
                OL.MODAL_OVERLAY, timeout=3
            )
            if modal_overlay.is_displayed():
                modal_overlay.click()  # Клик по оверлею закрывает модалку
                time.sleep(1)  # Даём время на анимацию закрытия
        except TimeoutException:
            pass  # Модалки нет — продолжаем
