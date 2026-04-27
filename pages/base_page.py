import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from locators.modal_locators import ModalLocators as ML

class BasePage:
    """Базовый класс для всех страниц"""
    
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
    
    @allure.step('Открыть страницу {url}')
    def open_page(self, url):
        self.driver.get(url)
        return self
    
    @allure.step('Ожидать загрузки страницы')
    def wait_for_page_load(self):
        self.wait.until(lambda driver: driver.execute_script('return document.readyState') == 'complete')
        return self
    
    
    @allure.step('Получить текущий URL')
    def get_current_url(self):
        """Получение текущего URL страницы"""
        return self.driver.current_url

    
    @allure.step('Ожидать видимости элемента {locator}')
    def wait_for_element_visible(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Ожидать кликабельности элемента {locator}')
    def wait_for_element_clickable(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.element_to_be_clickable(locator)
        )
    @allure.step('Проверять отображение элемента {locator}')
    def element_is_displaying(self, locator):
        return self.wait_for_element_visible(locator).is_displayed()

    @allure.step('Ожидать присутствия элемента {locator}')
    def wait_for_element_present(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.presence_of_element_located(locator)
        )
        
    @allure.step('Ожидать невидимости элемента {locator}')
    def wait_for_element_invisible(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step('Ожидать изменения текста элемента {locator}')
    def wait_for_text_change(self, locator, initial_text, timeout=None):
        """Ждет, пока текст элемента изменится относительно initial_text"""
        def text_has_changed(driver):
            element = driver.find_element(*locator)
            return element.text != initial_text
        return WebDriverWait(self.driver, timeout or self.timeout).until(text_has_changed)

    # --- Методы взаимодействия ---
    
    @allure.step('Найти элемент {locator}')
    def find_element(self, locator):
        return self.driver.find_element(*locator)
    
    @allure.step('Найти элементы {locator}')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)
    
    @allure.step('Кликнуть на элемент {locator}')
    def click_element(self, locator):
        self.close_modal_if_present()
        element = self.wait_for_element_clickable(locator)
        self.scroll_to_element(locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)
        return self
    
    @allure.step('Ввести текст в поле {locator}')
    def enter_text(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)
        return self
    
    @allure.step('Получить текст элемента {locator}')
    def get_element_text(self, locator):
        try:
            element = self.wait_for_element_visible(locator)
            return element.text
        except TimeoutException:
            return None
    
    @allure.step('Получить атрибут элемента {locator}')
    def get_element_attribute(self, locator, attribute):
        element = self.find_element(locator)
        return element.get_attribute(attribute)
    
    @allure.step('Проверить видимость элемента {locator}')
    def is_element_visible(self, locator):
        try:
            element = self.wait_for_element_visible(locator, timeout=5)
            return element.is_displayed()
        except:
            return False
    
    @allure.step('Прокрутить к элементу {locator}')
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
            element
        )
        return self
    
    @allure.step('Drag and Drop: {from_locator} -> {to_locator}')
    def drag_and_drop(self, from_locator, to_locator):
        source = self.wait_for_element_clickable(from_locator)
        target = self.wait_for_element_visible(to_locator)
        ActionChains(self.driver).drag_and_drop(source, target).perform()
        return self
    
    # --- Работа с модальными окнами ---

    @allure.step('Закрыть модальное окно если открыто')
    def close_modal_if_present(self):
        """Закрывает модальное окно через ожидание невидимости оверлея"""
        try:
            # Проверяем наличие оверлея быстро (5 сек)
            overlay = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(ML.MODAL_OVERLAY)
            )
            if overlay.is_displayed():
                # Кликаем по оверлею или кнопке закрытия
                close_btn = self.driver.find_element(*ML.CLOSE_BUTTON)
                if close_btn.is_displayed():
                    close_btn.click()
                else:
                    overlay.click()
                # Ждем полного закрытия
                self.wait_for_element_invisible(ML.MODAL_OVERLAY, timeout=10)
        except TimeoutException:
            pass  # Модалки нет — продолжаем
        return self

    @allure.step('Принудительно закрыть все модальные окна')
    def force_close_modals(self):
        """JS закрытие + ожидание"""
        self.driver.execute_script('''
            const modals = document.querySelectorAll('.Modal_modal_overlay__x2ZCr');
            modals.forEach(modal => modal.style.display = 'none');
        ''')
        self.wait_for_element_invisible(ML.MODAL_OVERLAY, timeout=5)
        return self