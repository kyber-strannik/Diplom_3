from selenium.webdriver.common.by import By

class RecoveryLocators:
    
    EMAIL_INPUT = (By.XPATH, "//input[@class='text input__textfield text_type_main-default']")
    PASSWORD_BUTTON = (By.XPATH, "//button[text() = 'Восстановить']")
    NEW_PASSWORD_FIELD = (By.XPATH, "//input[@name='Введите новый пароль']")
    SWITCH_VISION_PASSWORD= (By. XPATH, "//div[contains(@class,'input__icon input__icon-action')]")
