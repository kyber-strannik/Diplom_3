from selenium.webdriver.common.by import By


class Account_locators:    
    RECOVERY_PASSWORD = (By.XPATH, "//a[text()='Восстановить пароль']")
    LOGIN_EMAIL = (By.XPATH, "//input[@name='name']")
    LOGIN_PASSWORD = (By.XPATH, "//input[@name='Пароль']")
    LOGIN = (By.XPATH, "//button[text()='Войти']")
    ORDERS_HISTORY = (By.XPATH, "//a[text()='История заказов']")
    PROFILE = (By.XPATH, "//a[text()='Профиль']")
    QUIT = (By.XPATH, "//button[text()='Выход']")
    ORDER_ID = (By.XPATH, "(//p[contains(@class, 'text text_type_digits-default')])[1]")
