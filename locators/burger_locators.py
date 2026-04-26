from selenium.webdriver.common.by import By

class BurgerLocators:
    """Локаторы страницы конструктора бургеров"""
    
    # Заголовки и навигация
    PAGE_HEADER = (By.XPATH, '//h1[text() = "Соберите бургер"]')
    CONSTRUCTOR_TAB = (By.XPATH, './/p[contains(text(),"Конструктор")]')
    FEED_TAB = (By.XPATH, './/*[@href="/feed"]')
    
    # Ингредиенты
    INGREDIENT_ITEM = (By.XPATH, './/ul[@class="BurgerIngredients_ingredients__list__2A-mT"][1]/a[1]')
    INGREDIENT_NAME = (By.XPATH, './/ul[@class="BurgerIngredients_ingredients__list__2A-mT"][1]/a[1]/child::p')
    INGREDIENT_COUNTER = (By.XPATH, './/ul[@class="BurgerIngredients_ingredients__list__2A-mT"][1]/a[1]'
                                '/div[@class="counter_counter__ZNLkj counter_default__28sqi"]/p')
    
    # Модальное окно ингредиента
    INGREDIENT_MODAL = (By.XPATH, './/section[contains(@class, "Modal_modal__P3_V5")]')
    INGREDIENT_MODAL_TITLE = (By.XPATH, './/h2[text()="Детали ингредиента"]')
    INGREDIENT_MODAL_NAME = (By.XPATH, './/h2[text()="Детали ингредиента"]/following-sibling::p')
    CLOSE_INGREDIENT_MODAL = (By.XPATH, './/div[@class="Modal_modal__contentBox__sCy8X pt-10 pb-15"]'
                                 '/following-sibling::button')
    
    # Конструктор бургера
    BURGER_CONSTRUCTOR = (By.XPATH, './/section[contains(@class, "BurgerConstructor_basket")]')
    CONSTRUCTOR_ITEM = (By.XPATH, './/li[@class="BurgerConstructor_basket__listItem__aWMu1 mr-4"][2]/div')
    
    # Оформление заказа
    ORDER_BUTTON = (By.XPATH, './/*[@class="button_button__33qZ0 button_button_type_primary__1O7Bx '
                               'button_button_size_large__G21Vg"]')
    ORDER_MODAL =  (By.XPATH, './/*[@class="Modal_modal__contentBox__sCy8X pt-30 pb-30"]')
    ORDER_NUMBER = (By.XPATH, './/*[@class="Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m '
                          'text text_type_digits-large mb-8"]')
    CLOSE_ORDER_MODAL = (By.XPATH, './/div[@class="Modal_modal__contentBox__sCy8X pt-30 pb-30"]'
                               '/following-sibling::button')
    
    # Авторизацияs
    EMAIL_INPUT = (By.XPATH, '//input[@name="name" or @type="email"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@name="Пароль" or @type="password"]')
    LOGIN_BUTTON = (By.XPATH, './/button[contains(text(), "Войти")]')