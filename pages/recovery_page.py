import allure

from locators.recovery_locators import RecoveryLocators
from pages.base_pages import BasePage



class RecoveryPage(BasePage):


    def enter_email_recovery_acc(self):        
        self.check_element(RecoveryLocators.EMAIL_INPUT)
        self.wait_locator(RecoveryLocators.EMAIL_INPUT)
        self.send_keys(RecoveryLocators.EMAIL_INPUT,"test@ya.ru")
        self.click_button(RecoveryLocators.PASSWORD_BUTTON)

    def password_field_type(self):
        self.send_keys(RecoveryLocators.NEW_PASSWORD_FIELD, "password123")
        password_field = self.wait_locator(RecoveryLocators.NEW_PASSWORD_FIELD)
        if password_field.get_attribute("type") == "password":
            self.click_button(RecoveryLocators.SWITCH_VISION_PASSWORD)
            password_field = self.wait_locator(RecoveryLocators.NEW_PASSWORD_FIELD)
        return password_field.get_attribute("type")

