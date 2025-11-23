import allure

from pages.main_page import MainPage
from pages.account_page import AccountPage

@allure.feature("Проверка основного функционала")
class TestMainPage:
    @allure.title("переход по клику на «Конструктор»")
    def test_click_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.click_constructor()
        assert main_page.check_url("https://stellarburgers.education-services.ru/")
    
    @allure.title("переход по клику на «Лента заказов»")
    def test_click_orders_list(self, driver):
        main_page = MainPage(driver)
        main_page.click_orders_list()
        assert main_page.check_url("https://stellarburgers.education-services.ru/feed")

    @allure.title("если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_details_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.click_constructor()
        main_page.click_ingredient_check_details()
        assert "ingredient" in main_page.get_url()

    @allure.title("всплывающее окно закрывается кликом по крестику")
    def test_close_detail_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.click_constructor()
        main_page.click_ingredient_check_details()
        main_page.click_close_ingredients()
        assert "ingredient" in main_page.get_url() # 

    @allure.title("при добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента")
    def test_increase_counter_ingredient(self,driver):
        main_page = MainPage(driver)
        main_page.click_constructor()
        main_page.drag_and_drop_ingredient()
        assert main_page.return_quantity_ingredient() == '2'

    @allure.title("залогиненный пользователь может оформить заказ")
    def test_auth_user_create_order(self, driver, create_and_delete_user):
        main_page = MainPage(driver)
        main_page.click_personal_account()
        acc_page = AccountPage(driver)
        acc_page.logon_user_click_acc(create_and_delete_user)
        main_page.click_constructor()
        main_page.drag_and_drop_ingredient()
        assert main_page.order_creation_check() == 'Ваш заказ начали готовить'