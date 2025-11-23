from selenium.webdriver.common.by import By

class ListOrdersLocators:
    ORDER = (By.XPATH, "//h2[contains(@class, 'text_type_main-medium')]")
    INGREDIENTS = (By.XPATH, "//p[text()='Cостав']")
    ORDER_ID = (By.XPATH, "(//p[contains(@class, 'text text_type_digits-default')])[1]")
    COUNTER_ORDER_ALL_TIME = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__2MbrQ')])[1]")
    COUNTER_ORDER_DAY = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__2MbrQ')])[2]")
    ORDER_IN_WORK = (By.XPATH, "(//li[contains(@class, 'text text_type_digits-default mb-2')])[1]")






    # name = (By.XPATH, "//input[@placeholder = '* Имя']") 
    # surname = (By.XPATH, "//input[@placeholder = '* Фамилия']")
    # address = (By.XPATH, "//input[@placeholder = '* Адрес: куда привезти заказ']")
    # metro_state = (By.XPATH, "//input[@placeholder = '* Станция метро']")
    # metro = (By.XPATH, ".//div[text() = 'Митино']")
    # telephone = (By.XPATH, "//input[@placeholder = '* Телефон: на него позвонит курьер']")
    # next_button = (By.XPATH, '//*[@id="root"]//button[text()="Далее"]')
    # date_deliver = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    # renta_period = (By.XPATH, ".//span[@class='Dropdown-arrow']")
    # renta_period_day = (By.XPATH, ".//div[text() = 'сутки']")
    # color_black = (By.ID, 'black')
    # color_grey = (By.ID, 'grey')
    # comment = (By.XPATH, ".//input[@placeholder= 'Комментарий для курьера']")
    # cookie_button = (By.XPATH, "//button[@id = 'rcc-confirm-button']")    
    # order_button = (By.XPATH, "(.//button[text() = 'Заказать'])[2]")
    # yes_button = (By.XPATH, ".//button[text() = 'Да']")
    # order_text = (By.XPATH, ".//div[text() = 'Заказ оформлен']")
    # status_button = (By.XPATH, ".//button[text() = 'Посмотреть статус']")