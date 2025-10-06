from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    ORDER_CARD = (By.XPATH, "//li[contains(@class,'OrderHistory_listItem__2x95r')]")
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_orderBox__1xWdi') and contains(@class, 'Modal_modal__contentBox__sCy8X')]")
    ORDER_NUMBER = (By.XPATH, ".//h2[contains(@class, 'Modal_modal__title__')]")
    TOTAL_ORDERS = (By.XPATH, "//p[contains(text(),'Выполнено за все время')]/following-sibling::p")
    TODAY_ORDERS = (By.XPATH, "//p[contains(text(),'Выполнено за сегодня')]/following-sibling::p")
    ORDERS_IN_PROGRESS = (By.XPATH, "//li[contains(@class, 'text_type_digits-default')]")
    ORDER_IN_FEED = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__')]")