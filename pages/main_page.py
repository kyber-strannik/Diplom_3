import allure
import time

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver import ActionChains
from pages.base_pages import BasePage
from locators.main_locators import Main_locators


class MainPage(BasePage):
    def click_personal_account(self):
        self.check_element(Main_locators.PERSONAL_ACCOUNT)
        self.click_button(Main_locators.PERSONAL_ACCOUNT)   
    
    def click_constructor(self):
        self.check_element(Main_locators.CONSTRUCTOR_BUTTON)
        self.click_button(Main_locators.CONSTRUCTOR_BUTTON)
        self.check_element(Main_locators.CONSTRUCTOR_TEXT)

    def click_orders_list(self):
        self.check_element(Main_locators.ORDERS_LIST_BUTTON)
        self.click_button(Main_locators.ORDERS_LIST_BUTTON)
        self.check_element(Main_locators.ORDERS_LIST_TEXT)

    def click_ingredient_check_details(self):
        self.check_element(Main_locators.BUN_BUTTON)
        self.click_button(Main_locators.BUN_BUTTON)      
        self.wait_locator(Main_locators.DETAILS_INGREDIENT)
        self.check_element(Main_locators.DETAILS_INGREDIENT) 

    def click_close_ingredients(self):
        self.check_element(Main_locators.CLOSE_BUTTOM) 
        self.click_button(Main_locators.CLOSE_BUTTOM)   
        self.check_element(Main_locators.CONSTRUCTOR_TEXT)

    def drag_and_drop_ingredient(self):
        draggable = self.wait_locator(Main_locators.BUN_BUTTON)
        droppable = self.wait_locator(Main_locators.UP_BUN_BURGER_CONSTRUCTOR)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(draggable, droppable).perform()

    def return_quantity_ingredient(self):
        self.check_element(Main_locators.QUANTITY_INGREDIENT)
        quant = self.get_text(Main_locators.QUANTITY_INGREDIENT)
        return quant

    def order_creation_check(self):
        self.click_button(Main_locators.CREATE_ORDER)
        self.check_element(Main_locators.ORDER_ID_TEXT)
        status = self.get_text(Main_locators.ORDER_STATUS)
        return status
    
    def create_order_click_close(self):
        self.click_button(Main_locators.CREATE_ORDER)
        time.sleep(5)
        self.wait_locator(Main_locators.ORDER_NUMBER)
        self.wait_locator(Main_locators.ORDER_STATUS)
        self.wait_locator(Main_locators.ORDER_ID_TEXT)
        self.check_element(Main_locators.ORDER_NUMBER)
        self.check_element(Main_locators.ORDER_STATUS)
        self.check_element(Main_locators.ORDER_ID_TEXT)
        self.wait_locator(Main_locators.CLOSE_BUTTON_ORDER)
        self.click_button(Main_locators.CLOSE_BUTTON_ORDER)

    def create_order_get_id_click_close(self):
        self.click_button(Main_locators.CREATE_ORDER)
        time.sleep(5)
        self.wait_locator(Main_locators.NEW_ORDER_NUMBER)
        number = self.get_text(Main_locators.NEW_ORDER_NUMBER)
        self.wait_locator(Main_locators.CLOSE_BUTTON_ORDER)
        self.click_button(Main_locators.CLOSE_BUTTON_ORDER)
        return number







    # def drag_and_drop_2(self):
    # draggable = find_element(By.ID, "draggable")
    # droppable = driver.find_element(By.ID, "droppable")
    # ActionChains(driver) \
    #     .drag_and_drop(draggable, droppable) \
    #     .perform()
    # def click_login_button(self):
    #     self.check_element_is_clickable(main_locators.PERSONAL_ACCOUNT)
    #     self.click_button(main_locators.PERSONAL_ACCOUNT)    



    # @allure.step ("Открыть страницу stellarburgers")
    # def open_main_page(self):
    #     self.open_main_page

    # @allure.step('Нажать по кнопке Заказать сверху')
    # def top_order_button_click(self):
    #     self.click_button(main_locators.order_button_1)

    # @allure.step('Нажать по кнопке Заказать снизу')
    # def bot_order_button_click(self):
    #     self.click_button(main_locators.order_button_2)

    # @allure.step('Переход к списку вопросов')
    # def scroll_to_questions(self):
    #     self.scroll_to(main_locators.questions)

    # @allure.step('Нажать на вопрос')
    # def click_question_button(self, question_button_locator):
    #     self.scroll_to_questions()
    #     self.click_button(question_button_locator)

    # @allure.step('Получение текста вопроса')
    # def get_text_question(self, question_button_locator, question_text_locator):
    #     self.click_question_button(question_button_locator)
    #     text_question = self.get_text_question(question_text_locator)
    #     return text_question

    # @allure.step('Нажать по логотипу Яндекса')
    # def yandex_logo_click(self):
    #     self.click_button(main_locators.logo_yandex)

    # @allure.step('Нажать по логотипу Самоката')
    # def scooter_logo_click(self):
    #    self.click_button(main_locators.logo_scooter)

    # @allure.step('Нажать cookies Все привыкли')
    # def cookie_agree(self):
    #     self.click_button(main_locators.cookie_button)

