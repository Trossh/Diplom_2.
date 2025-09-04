from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/']")
    ORDER_FEED_BUTTON = (By.XPATH, "//a[@href='/feed']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")
    BUNS_SECTION = (By.XPATH, "//h2[contains(text(),'Булки')]")
    INGREDIENT_ITEM = (By.XPATH, "//div[contains(@class,'BurgerIngredient_ingredient__')]")
    INGREDIENT_COUNTER = (By.XPATH, ".//div[contains(@class, 'counter_counter__ZNLkj')]")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(),'Оформить заказ')]")
    ORDER_MODAL = (By.XPATH, "//div[contains(@class,'Modal_modal__')]")
    ORDER_NUMBER = (By.XPATH, ".//h2[contains(@class,'Modal_modal__title__')]")
    CONSTRUCTOR_DROP_AREA = (By.XPATH, "//div[contains(@class,'BurgerConstructor_basket__')]")
    INGREDIENT_IN_CONSTRUCTOR = (By.XPATH, "//div[contains(@class,'BurgerConstructor_ingredient__')]")
    CONSTRUCTOR_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_constructor')]")


