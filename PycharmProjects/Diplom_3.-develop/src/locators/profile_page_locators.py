from selenium.webdriver.common.by import By

class ProfilePageLocators:
    PROFILE_LINK = (By.XPATH, "//a[contains(@href,'/account/profile')]")
    ORDER_HISTORY_LINK = (By.LINK_TEXT, "История заказов")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(),'Выход')]")
    ORDER_HISTORY_ITEMS = (By.XPATH, "//div[contains(@class, 'OrderHistory_orderItem__')]")
