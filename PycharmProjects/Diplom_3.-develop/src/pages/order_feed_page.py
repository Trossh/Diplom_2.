from .base_page import BasePage
from src.locators.order_feed_page_locators import OrderFeedPageLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from src.config import Config
import allure
from selenium.webdriver.common.by import By

class OrderFeedPage(BasePage):
    @allure.step("Кликнуть на заказ с индексом {index}")
    def click_order(self, index=0):
        orders = self.find_elements(OrderFeedPageLocators.ORDER_CARD)
        if orders:
            orders[index].click()

    @allure.step("Проверить видимость модального окна заказа")
    def is_order_modal_visible(self, timeout=5):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(OrderFeedPageLocators.ORDER_MODAL)
            ) is not None
        except TimeoutException:
            return False

    @allure.step("Получить количество заказов за все время")
    def get_total_orders_count(self):
        try:
            element = WebDriverWait(self.driver, 15).until(
                EC.visibility_of_element_located(OrderFeedPageLocators.TOTAL_ORDERS)
            )
            return int(element.text) if element.text.isdigit() else 0
        except:
            return 0

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        try:
            element = WebDriverWait(self.driver, 15).until(
                EC.visibility_of_element_located(OrderFeedPageLocators.TODAY_ORDERS)
            )
            return int(element.text) if element.text.isdigit() else 0
        except:
            return 0

    @allure.step("Перейти на страницу ленты заказов")
    def go_to_order_feed_page(self):
        self.driver.get(Config.ORDER_FEED_URL)

    @allure.step("Проверить, что находимся на странице ленты заказов")
    def is_order_feed_page(self):
        return Config.ORDER_FEED_URL in self.get_current_url()

    @allure.step("Получить номера заказов в работе")
    def get_orders_in_progress(self, timeout=10):
        try:
            elements = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(OrderFeedPageLocators.ORDERS_IN_PROGRESS)
            )
            return [element.text.strip() for element in elements]
        except TimeoutException:
            return []
        except Exception as e:
            print(f"Ошибка: {str(e)}")
            return []

