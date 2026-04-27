from selenium.webdriver.common.by import By

class OrderLocators:
    """Локаторы страницы ленты заказов"""
    
    # Навигация
    FEED_TAB = (By.XPATH, './/*[@href="/feed"]')
    CONSTRUCTOR_TAB = (By.XPATH, './/p[contains(text(),"Конструктор")]')
    ORDER_HISTORY_LINK = (By.XPATH, '//a[text() = "История заказов"]')
    ACCOUNT_TAB = (By.XPATH, './/*[@href="/account"]')
    
    # Заказы
    ORDER_BUTTON =  (By.XPATH, '//button[text() = "Оформить заказ"]')
    ORDER_MODAL = (By.XPATH, './/*[@class="Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10"]')
    ORDER_NUMBER_FEED =  (By.XPATH, '(//p[@class="text text_type_digits-default"])[1]') 
    ORDER_NUMBER_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow' )]")
    ORDER_IN_PROGRESS = (By.XPATH, ".//p[text()='Ваш заказ начали готовить']")
    CLOSE_ORDER_MODAL = (By.XPATH, '(//button[@type="button" and contains(@class, "Modal_modal__close_modified")])[1]')
    
    # История заказов
    ORDER_HISTORY_ITEM = (By.CSS_SELECTOR, 'li[class*="OrderHistory_listItem"]:first-child')
    ORDER_NUMBER_IN_HISTORY = (By.XPATH, '//p[@class="text text_type_digits-default"]')
    ORDER_DETAILS_MODAL = (By.XPATH, './/div[contains(@class, "Modal_orderBox") and contains(@class, "Modal_modal__contentBox")]')
    
    # Статистика
    ORDERS_DONE_TODAY = (By.XPATH, '(//p[contains(@class, "OrderFeed_number")])[2]')
    ORDERS_DONE_ALL_TIME = (By.XPATH, '(//p[contains(@class, "OrderFeed_number")])[1]')
    
    # Лента заказов в реальном времени
    ORDER_IN_FEED = (By.XPATH, './/ul[@class="OrderFeed_orderList__cBvyi"]/li[1]')
    ORDER_NUMBER_IN_FEED = (By.XPATH, '(//p[@class="text text_type_digits-default"])[1]')
    
    # Ингредиенты
    INGREDIENT_ITEM = (By.XPATH, './/ul[@class="BurgerIngredients_ingredients__list__2A-mT"][1]/a[1]')
    BURGER_CONSTRUCTOR = (By.XPATH, '//section[contains(@class, "BurgerConstructor_basket")]')
    
    # Авторизация
    EMAIL_INPUT = (By.XPATH, '//input[@name="name" or @type="email"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@name="Пароль" or @type="password"]')
    LOGIN_BUTTON = (By.XPATH, './/button[contains(text(), "Войти")]')

    MODAL_OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")