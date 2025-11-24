import allure

from pages.main_page import MainPage
from pages.account_page import AccountPage

@allure.feature("Личный кабинет")
class TestPersonalAccount:
    @allure.title("переход по клику на «Личный кабинет»")
    def test_click_personal_account(self, driver, create_and_delete_user):
        main_page = MainPage(driver)
        main_page.click_personal_account()     
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        assert "profile" in acc_page.get_url()
    
    @allure.title("переход в раздел «История заказов»")
    def test_click_orders_history(self, driver, create_and_delete_user):
        main_page = MainPage(driver)
        main_page.click_personal_account()      
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        acc_page.click_orders_history()
        assert "order-history" in acc_page.get_url()

    @allure.title("выход из аккаунта")
    def test_logout(self, driver, create_and_delete_user):
        main_page = MainPage(driver)
        main_page.click_personal_account()        
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        acc_page.click_quit()
        assert "login" in acc_page.get_url()    
  
        