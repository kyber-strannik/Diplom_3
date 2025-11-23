import allure

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    @allure.step('Драйвер создан')
    def __init__(self, driver):
        self.driver = driver    

    @allure.step('Получить url')
    def get_url(self):
        return self.driver.current_url

    @allure.step('Ожидание элемента')
    def wait_locator(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))    

    @allure.step('Нажать на кнопку')
    def click_button(self, locator):
        self.wait_locator(locator).click()    

    @allure.step('Ввести символы') 
    def send_keys(self, locator, text):
        self.wait_locator(locator).send_keys(text)

    @allure.step('Получить текст') 
    def get_text(self, locator):        
        return self.wait_locator(locator).text

    @allure.step('Переход к элементу') 
    def scroll_to(self, locator):
        element = self.wait_locator(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        
    @allure.step('Отображение элемента') 
    def check_element(self, locator):
        return self.wait_locator(locator).is_displayed()    

    @allure.step("Проверить URL вкладки")
    def check_url(self, expected_url):
       actual_url = self.driver.current_url
       return actual_url == expected_url

    @allure.step("Cравнить полученный и ожидаемый URL вкладки")
    def wait_and_check_url(self, expected_url):
        try:
            WebDriverWait(self.driver, 20).until(EC.url_to_be(expected_url))
            return True
        except Exception:
            return False



