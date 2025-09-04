import allure
from src.pages.main_page import MainPage
from src.pages.login_page import LoginPage
from src.pages.order_feed_page import OrderFeedPage
from src.data import registered_user



@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Открытие деталей заказа")
    def test_order_details_modal(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.go_to_order_feed_page()
        order_feed_page.click_order()
        assert order_feed_page.is_order_modal_visible()

    @allure.title("Проверка отображения ленты заказов")
    def test_order_feed_display(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.go_to_order_feed_page()
        assert order_feed_page.is_order_feed_page()

    @allure.title("Счетчик 'Выполнено за все время' увеличивается при новом заказе")
    def test_total_orders_counter_increases(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.go_to_site()
        main_page.click_personal_account()
        login_page.login(registered_user['email'], registered_user['password'])
        order_feed_page.go_to_order_feed_page()
        initial_total_orders = order_feed_page.get_total_orders_count()
        main_page.go_to_site()
        main_page.add_bun_to_constructor(0)
        main_page.wait_for_order_button_enabled()
        main_page.click_order_button()
        assert main_page.is_order_modal_visible(), "Модальное окно заказа не появилось"
        main_page.close_order_modal()
        order_feed_page.go_to_order_feed_page()
        new_total_orders = order_feed_page.get_total_orders_count()
        assert new_total_orders > initial_total_orders, \
            f"Счетчик не увеличился: было {initial_total_orders}, стало {new_total_orders}"

    @allure.title("Счетчик 'Выполнено за сегодня' увеличивается при новом заказе")
    def test_today_orders_counter_increases(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.go_to_site()
        main_page.click_personal_account()
        login_page.login(registered_user['email'], registered_user['password'])
        order_feed_page.go_to_order_feed_page()
        initial_today_orders = order_feed_page.get_today_orders_count()
        main_page.go_to_site()
        main_page.add_bun_to_constructor(0)
        main_page.wait_for_order_button_enabled()
        main_page.click_order_button()
        assert main_page.is_order_modal_visible(), "Модальное окно заказа не появилось"
        main_page.close_order_modal()
        order_feed_page.go_to_order_feed_page()
        new_today_orders = order_feed_page.get_today_orders_count()
        assert new_today_orders > initial_today_orders, \
            f"Счетчик за сегодня не увеличился: было {initial_today_orders}, стало {new_today_orders}"

    @allure.title("Номер заказа появляется в разделе 'В работе'")
    def test_order_appears_in_progress(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.go_to_site()
        main_page.click_personal_account()
        login_page.login(registered_user['email'], registered_user['password'])
        main_page.go_to_site()
        main_page.add_bun_to_constructor(0)
        main_page.wait_for_order_button_enabled()
        main_page.click_order_button()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()
        order_feed_page.go_to_order_feed_page()
        orders_in_progress = order_feed_page.get_orders_in_progress()
        assert any(order_number in order for order in orders_in_progress), \
            f"Заказ {order_number} не найден в разделе 'В работе': {orders_in_progress}"

