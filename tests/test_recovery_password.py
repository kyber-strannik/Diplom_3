import allure

from pages.main_page import MainPage
from pages.recovery_page import RecoveryPage
from pages.account_page import AccountPage
from locators.recovery_locators import RecoveryLocators

@allure.feature("Восстановление пароля")
class TestRecoveryPage:
    @allure.title("переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_password_recovery(self, driver):
        main_page = MainPage(driver)
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.click_recovery_password()
        assert acc_page.check_element(RecoveryLocators.EMAIL_INPUT)

    @allure.title("ввод почты и клик по кнопке «Восстановить»")
    def test_password_recovery_and_enter_email(self, driver):
        password_recovery_page = RecoveryPage(driver)
        main_page = MainPage(driver)
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.click_recovery_password()
        password_recovery_page.enter_email_recovery_acc()        
        assert main_page.wait_and_check_url("https://stellarburgers.education-services.ru/reset-password")

    @allure.title("клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его")        
    def test_visible_password_recovery_acc(self, driver):
        password_recovery_page = RecoveryPage(driver)
        main_page = MainPage(driver)
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.click_recovery_password()
        password_recovery_page.enter_email_recovery_acc() 
        assert password_recovery_page.password_field_type() == "text"
