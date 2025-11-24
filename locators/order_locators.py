from selenium.webdriver.common.by import By

class ListOrdersLocators:
    ORDER = (By.XPATH, "//h2[contains(@class, 'text_type_main-medium')]")
    INGREDIENTS = (By.XPATH, "//p[text()='Cостав']")
    ORDER_ID = (By.XPATH, "(//p[contains(@class, 'text text_type_digits-default')])[1]")
    COUNTER_ORDER_ALL_TIME = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__2MbrQ')])[1]")
    COUNTER_ORDER_DAY = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__2MbrQ')])[2]")
    ORDER_IN_WORK = (By.XPATH, "(//li[contains(@class, 'text text_type_digits-default mb-2')])[1]")
