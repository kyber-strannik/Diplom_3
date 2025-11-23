import allure

from pages.base_pages import BasePage
from locators.account_locators import Account_locators
from locators.main_locators import Main_locators


class AccountPage(BasePage):
    def click_recovery_password(self):
        self.check_element(Account_locators.RECOVERY_PASSWORD)
        self.click_button(Account_locators.RECOVERY_PASSWORD)

    def logon_user_click_acc(self, create_and_delete_user):
        json = create_and_delete_user
        email = json["email"]
        password = json["password"]
        self.check_element(Account_locators.LOGIN_EMAIL)
        self.send_keys(Account_locators.LOGIN_EMAIL, email)
        self.send_keys(Account_locators.LOGIN_PASSWORD, password)
        self.click_button(Account_locators.LOGIN)
        self.click_button(Main_locators.PERSONAL_ACCOUNT)
        self.wait_locator(Account_locators.PROFILE)

    def click_orders_history(self):
        self.click_button(Account_locators.ORDERS_HISTORY)

    def click_quit(self):
        self.click_button(Account_locators.QUIT)
        self.wait_and_check_url("https://stellarburgers.education-services.ru/login") 

    def get_order_number_acc(self):
        self.check_element(Account_locators.ORDER_ID)
        number = self.get_text(Account_locators.ORDER_ID)
        return number
