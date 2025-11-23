import allure

from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.account_page import AccountPage

@allure.feature("Раздел «Лента заказов»")
class TestListOrders:
    @allure.title("если кликнуть на заказ, откроется всплывающее окно с деталями")
    def test_click_order_check_details(self, driver):
        main_page = MainPage(driver)
        main_page.click_orders_list()
        order_page = OrderPage(driver)
        order_page.click_order_ingredients_and_check()
        assert "feed" in order_page.get_url()

    @allure.title("заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»")
    def test_comparison_history_with_list_orders(self, driver, create_and_delete_user):
        main_page = MainPage(driver)        
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        main_page.click_constructor()
        main_page.drag_and_drop_ingredient()
        main_page.create_order_click_close()
        main_page.click_orders_list()
        order_page = OrderPage(driver)
        number_order_list_order = order_page.get_order_number()
        main_page = MainPage(driver)
        main_page.click_personal_account()   
        acc_page = AccountPage(driver)
        acc_page.click_orders_history()
        number_order_personal_acc = acc_page.get_order_number_acc()
        assert number_order_list_order == number_order_personal_acc      

    @allure.title("при создании нового заказа счётчик Выполнено за всё время увеличивается")
    def test_counter_all_time(self, driver, create_and_delete_user):
        main_page = MainPage(driver)        
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        main_page.click_orders_list()
        order_page = OrderPage(driver)
        counter_value_before_order = order_page.get_ammount_orders_all_time()        
        main_page.click_constructor()
        main_page.drag_and_drop_ingredient()
        main_page.create_order_click_close()
        main_page.click_orders_list()
        counter_value_after_order = order_page.get_ammount_orders_all_time()
        assert counter_value_before_order < counter_value_after_order

    @allure.title("при создании нового заказа счётчик Выполнено за сегодня увеличивается")
    def test_counter_today(self, driver, create_and_delete_user):
        main_page = MainPage(driver)        
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        main_page.click_orders_list()
        order_page = OrderPage(driver)
        counter_value_before_order = order_page.get_ammount_orders_today()        
        main_page.click_constructor()
        main_page.drag_and_drop_ingredient()
        main_page.create_order_click_close()
        main_page.click_orders_list()
        counter_value_after_order = order_page.get_ammount_orders_today()
        assert counter_value_before_order < counter_value_after_order

    @allure.title("после оформления заказа его номер появляется в разделе В работе")
    def test_order_in_work(self, driver, create_and_delete_user):
        main_page = MainPage(driver)
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        main_page.click_constructor()
        main_page.drag_and_drop_ingredient()
        id_new_order = main_page.create_order_get_id_click_close()        
        main_page.click_orders_list()        
        order_page = OrderPage(driver)
        order_id_list_order = order_page.get_id_order_in_work()        
        assert str(int(order_id_list_order)) == id_new_order


