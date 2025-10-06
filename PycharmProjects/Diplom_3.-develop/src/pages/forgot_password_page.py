from .base_page import BasePage
from src.locators.forgot_password_page_locators import ForgotPasswordPageLocators
from src.config import Config
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
import time

class ForgotPasswordPage(BasePage):
    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль: {password}")
    def enter_password(self, password):
        self.send_keys(ForgotPasswordPageLocators.PASSWORD_INPUT, password)

    @allure.step("Кликнуть на кнопку восстановления")
    def click_restore_button(self, timeout=20):
        self.click(ForgotPasswordPageLocators.RESTORE_BUTTON, timeout)
        WebDriverWait(self.driver, timeout).until(
            EC.any_of(
                EC.visibility_of_element_located(ForgotPasswordPageLocators.MODAL_WINDOW),
                EC.url_contains("reset-password")
            )
        )

    @allure.step("Кликнуть на кнопку показать пароль")
    def click_show_password_button(self):
        self.click(ForgotPasswordPageLocators.SHOW_PASSWORD_BUTTON)
        time.sleep(1)

    @allure.step("Проверить активность поля ввода пароля")
    def is_password_input_active(self):
        password_input = self.find_element(ForgotPasswordPageLocators.PASSWORD_INPUT)
        return password_input.get_attribute("type") == "text"

    @allure.step("Проверить, что пароль скрыт")
    def is_password_hidden(self):
        try:
            hidden_input = self.find_element(ForgotPasswordPageLocators.PASSWORD_INPUT_HIDDEN, timeout=2)
            return True
        except:
            return False

    @allure.step("Перейти на страницу восстановления пароля")
    def go_to_forgot_password_page(self):
        self.driver.get(Config.FORGOT_PASSWORD_URL)

    @allure.step("Проверить, что находимся на странице восстановления пароля")
    def is_forgot_password_page(self):
        return self.wait_for_url(Config.FORGOT_PASSWORD_URL)