import allure
from src.pages.main_page import MainPage
from src.pages.login_page import LoginPage
from src.pages.profile_page import ProfilePage
from src.pages.base_page import BasePage
from src.data import registered_user



@allure.feature("Личный кабинет")
class TestUserProfile:
    @allure.title("Переход в личный кабинет")
    def test_navigate_to_personal_account(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        base_page = BasePage(driver)
        main_page.go_to_site()
        current_url = base_page.get_current_url()
        main_page.click_personal_account()
        login_page.login(registered_user['email'], registered_user['password'])
        assert "site" in current_url

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        base_page = BasePage(driver)
        current_url = base_page.get_current_url()
        main_page.go_to_site()
        main_page.click_personal_account()
        login_page.login(registered_user['email'], registered_user['password'])
        assert "site" in current_url

    @allure.title("Переход в раздел истории заказов")
    def test_navigate_to_order_history(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        profile_page = ProfilePage(driver)
        base_page = BasePage(driver)
        current_url = base_page.get_current_url()
        main_page.go_to_site()
        main_page.click_personal_account()
        login_page.login(registered_user['email'], registered_user['password'])
        main_page.click_personal_account()
        profile_page.click_order_history()
        assert "order-history" in current_url
        assert profile_page.is_order_history_visible()