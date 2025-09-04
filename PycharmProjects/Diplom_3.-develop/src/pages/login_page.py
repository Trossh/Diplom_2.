from .base_page import BasePage
from src.locators.login_page_locators import LoginPageLocators
from src.config import Config
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class LoginPage(BasePage):
    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Кликнуть на кнопку входа")
    def click_login_button(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Кликнуть на ссылку 'Забыли пароль'")
    def click_forgot_password_link(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Выполнить вход с email: {email}")
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )

    @allure.step("Проверить, что находимся на странице входа")
    def is_login_page(self):
        return Config.LOGIN_URL in self.get_current_url()