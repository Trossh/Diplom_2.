from .base_page import BasePage
from src.locators.profile_page_locators import ProfilePageLocators
from src.config import Config
import allure


class ProfilePage(BasePage):
    @allure.step("Кликнуть на историю заказов")
    def click_order_history(self, timeout=15):
        self.click(ProfilePageLocators.ORDER_HISTORY_LINK, timeout)

    @allure.step("Кликнуть на кнопку выхода")
    def click_logout(self):
        self.click(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Проверить видимость истории заказов")
    def is_order_history_visible(self):
        return self.is_element_visible(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step("Перейти на страницу профиля")
    def go_to_profile_page(self):
        self.driver.get(Config.PROFILE_URL)

    @allure.step("Проверить, что находимся на странице профиля")
    def is_profile_page(self):
        return self.wait_for_url(Config.PROFILE_URL)


