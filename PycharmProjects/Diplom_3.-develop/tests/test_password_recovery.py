import allure
from src.pages.main_page import MainPage
from src.pages.login_page import LoginPage
from src.pages.forgot_password_page import ForgotPasswordPage
from src.data import *
from src.data import test_password
from src.pages.base_page import BasePage


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля")
    def test_navigate_to_password_recovery(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        main_page.go_to_site()
        base_page = BasePage(driver)
        current_url = base_page.get_current_url()
        main_page.click_personal_account()
        login_page.click_forgot_password_link()
        assert "forgot-password" in current_url

    @allure.title("Ввод почты и восстановление пароля")
    def test_password_recovery_process(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        base_page = BasePage(driver)
        current_url = base_page.get_current_url()
        forgot_password_page.go_to_forgot_password_page()
        forgot_password_page.enter_email(test_email)
        forgot_password_page.click_restore_button()
        assert "reset-password" in current_url

    @allure.title("Показать/скрыть пароль при восстановлении*")
    def test_show_hide_password(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.go_to_forgot_password_page()
        forgot_password_page.enter_email(test_email)
        forgot_password_page.click_restore_button()
        forgot_password_page.enter_password(test_password)
        assert forgot_password_page.is_password_hidden()
        forgot_password_page.click_show_password_button()
        assert forgot_password_page.is_password_input_active()