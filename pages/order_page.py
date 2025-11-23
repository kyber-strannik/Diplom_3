import allure

from pages.base_pages import BasePage
from locators.order_locators import ListOrdersLocators


class OrderPage(BasePage):
    def click_order_ingredients_and_check(self):
        self.check_element(ListOrdersLocators.ORDER)
        self.click_button(ListOrdersLocators.ORDER)
        self.check_element(ListOrdersLocators.INGREDIENTS)

    def get_order_number(self):
        self.check_element(ListOrdersLocators.ORDER_ID)
        number = self.get_text(ListOrdersLocators.ORDER_ID)
        return number
    
    def get_ammount_orders_all_time(self):
        self.check_element(ListOrdersLocators.COUNTER_ORDER_ALL_TIME)
        number = self.get_text(ListOrdersLocators.COUNTER_ORDER_ALL_TIME)
        return number
    
    def get_ammount_orders_today(self):
        self.check_element(ListOrdersLocators.COUNTER_ORDER_DAY)
        number = self.get_text(ListOrdersLocators.COUNTER_ORDER_DAY)
        return number
    
    def get_id_order_in_work(self):
        self.check_element(ListOrdersLocators.ORDER_IN_WORK)
        number = self.get_text(ListOrdersLocators.ORDER_IN_WORK)
        return number
    