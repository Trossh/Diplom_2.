from .base_page import BasePage
from src.locators.main_page_locators import MainPageLocators
from src.locators.ingredient_modal_locators import IngredientModalLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException,ElementClickInterceptedException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import allure


class MainPage(BasePage):
    @allure.step("Кликнуть на конструктор")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть на ленту заказов")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть на личный кабинет")
    def click_personal_account(self):
        self.click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Кликнуть на ингредиент с индексом {index}")
    def click_ingredient(self, index=0):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_ITEM)
        if index < len(ingredients):
            ingredients[index].click()

    @allure.step("Закрыть модальное окно ингредиента")
    def close_ingredient_modal(self):
        self.click(IngredientModalLocators.CLOSE_BUTTON)
        WebDriverWait(self.driver, 15).until(
            EC.invisibility_of_element_located(IngredientModalLocators.MODAL)
        )

    @allure.step("Проверить видимость модального окна ингредиента")
    def is_ingredient_modal_visible(self, timeout=5):
        return self.is_element_visible(IngredientModalLocators.MODAL, timeout)

    @allure.step("Кликнуть на кнопку оформления заказа")
    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.ORDER_MODAL)
        )

    @allure.step("Проверить видимость модального окна заказа")
    def is_order_modal_visible(self, timeout=10):
        return self.is_element_visible(MainPageLocators.ORDER_MODAL, timeout)

    @allure.step("Проверить видимость конструктора")
    def is_constructor_visible(self):
        return self.is_element_visible(MainPageLocators.BUNS_SECTION)

    @allure.step("Дождаться загрузки конструктора")
    def wait_for_constructor_loaded(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )

    @allure.step("Дождаться появления ингредиентов")
    def wait_for_ingredients_loaded(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(MainPageLocators.INGREDIENT_ITEM)
        )

    @allure.step("Добавить булку в конструктор")
    def add_bun_to_constructor(self, index=0):
        buns = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(MainPageLocators.INGREDIENT_ITEM)
        )
        constructor_area = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        action = ActionChains(self.driver)
        action.drag_and_drop(buns[index], constructor_area).perform()


    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        try:
            order_modal = WebDriverWait(self.driver, 15).until(
                EC.visibility_of_element_located(MainPageLocators.ORDER_MODAL)
            )
            WebDriverWait(self.driver, 10).until(
                lambda driver: order_modal.find_element(*MainPageLocators.ORDER_NUMBER).text != "9999"
            )
            order_number_element = order_modal.find_element(*MainPageLocators.ORDER_NUMBER)
            return order_number_element.text

        except Exception as e:
            return f"Ошибка: {str(e)}"

    @allure.step("Закрытие модального окна")
    def close_order_modal(self):
        try:
            close_button = WebDriverWait(self.driver, 15).until(
                EC.element_to_be_clickable(IngredientModalLocators.CLOSE_BUTTON)
            )
            try:
                close_button.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", close_button)

        except TimeoutException:
            try:
                overlay = WebDriverWait(self.driver, 5).until(
                    EC.element_to_be_clickable(IngredientModalLocators.MODAL_OVERLAY)
                )
                overlay.click()
            except:
                ActionChains(self.driver).send_keys(Keys.ESCAPE).perform()
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(MainPageLocators.ORDER_MODAL)
        )

    @allure.step("Проверить, что кнопка заказа активна")
    def is_order_button_enabled(self):
        order_button = self.find_element(MainPageLocators.ORDER_BUTTON)
        return order_button.is_enabled()

    @allure.step("Дождаться активности кнопки заказа")
    def wait_for_order_button_enabled(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: self.is_order_button_enabled()
        )

    @allure.step("Проверить, что ингредиенты добавлены в конструктор")
    def are_ingredients_in_constructor(self):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_IN_CONSTRUCTOR)
        return len(ingredients) > 0

    @allure.step("Получить значение счетчика ингредиента {index}")
    def get_ingredient_counter_value(self, index=0):
        try:
            counters = self.find_elements(MainPageLocators.INGREDIENT_COUNTER)
            if index < len(counters):
                text = counters[index].text.strip()
                return int(text) if text.isdigit() else 0
        except:
            pass
        return 0

    @allure.step("Дождаться увеличения счетчика ингредиента {index}")
    def wait_for_counter_increase(self, index=0, initial_value=0, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda driver: self.get_ingredient_counter_value(index) > initial_value
            )
            return True
        except TimeoutException:
            return False

