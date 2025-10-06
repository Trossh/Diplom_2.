from selenium.webdriver.common.by import By


class IngredientModalLocators:
    MODAL = (By.CLASS_NAME, "Modal_modal__P3_V5")
    CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")
    CLOSE_BUTTON_CSS = (By.CSS_SELECTOR, "button.Modal_modal__close")
    OVERLAY_CSS = (By.CSS_SELECTOR, "div[class*='modal_overlay']")
    CLOSE_BUTTON_DATA = (By.XPATH, "//button[@data-dismiss='modal']")