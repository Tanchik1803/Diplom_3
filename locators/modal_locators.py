from selenium.webdriver.common.by import By

class ModalLocators:
    """Общие локаторы модальных окон"""
    
    # Оверлей модального окна (универсальный селектор для закрытия)
    MODAL_OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")
    
    # Кнопка закрытия модального окна
    CLOSE_BUTTON = (By.CSS_SELECTOR, "button.Modal_modal__close_modified")
    
    # Заголовок модального окна заказа
    ORDER_MODAL_TITLE = (By.CSS_SELECTOR, "h2.Modal_modal__title__2L34m")
    
    # Номер заказа в модальном окне
    ORDER_NUMBER = (By.CSS_SELECTOR, "p.text_type_digits-large")