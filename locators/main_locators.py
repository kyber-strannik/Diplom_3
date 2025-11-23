from selenium.webdriver.common.by import By
        
class Main_locators:
    
    PERSONAL_ACCOUNT = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    CONSTRUCTOR_TEXT = (By.XPATH, "//h1[text()='Соберите бургер']")
    ORDERS_LIST_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    ORDERS_LIST_TEXT = (By.XPATH, "//h1[text()='Лента заказов']")
    BUN_BUTTON = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']")
    DETAILS_INGREDIENT = (By.XPATH, "//h2[text()='Детали ингредиента']")
    CLOSE_BUTTOM = (By.XPATH, "//button[@type='button']")
    UP_BUN_BURGER_CONSTRUCTOR = (By.XPATH, "//span[@class='constructor-element__text' and text()='Перетяните булочку сюда (верх)']")
    QUANTITY_INGREDIENT = (By.XPATH, "//p[@class='counter_counter__num__3nue1']")
    CREATE_ORDER = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_ID_TEXT = (By.XPATH, "//p[text()='идентификатор заказа']")
    ORDER_STATUS = (By.XPATH, "//p[text()='Ваш заказ начали готовить']")
    ORDER_NUMBER = (By.XPATH, "(//p[contains(@class, 'counter_counter__num__3nue1')])[2]")
    NEW_ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8')]")
    CLOSE_BUTTON_ORDER = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified') and contains(@class, 'Modal_modal__close')]")


