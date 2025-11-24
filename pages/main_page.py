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







   
