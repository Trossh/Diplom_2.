import requests
import allure
import time


@allure.feature("User Orders")
@allure.story("API эндпоинт /api/orders")
class TestUserOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_user_orders_with_auth(self, base_url, registered_user, auth_header, ingredients_data):
        ingredients = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
        order_data = {"ingredients": ingredients}
        orders_url = f"{base_url}/api/orders"
        create_response = requests.post(orders_url, json=order_data, headers=auth_header)
        assert create_response.status_code == 200

        time.sleep(1)

        response = requests.get(orders_url, headers=auth_header)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "orders" in response_data
        assert "total" in response_data
        assert "totalToday" in response_data
        assert len(response_data["orders"]) > 0

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_user_orders_without_auth(self, base_url):
        url = f"{base_url}/api/orders"
        response = requests.get(url)

        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "You should be authorised"

    @allure.title("Получение заказов пользователя без заказов")
    def test_get_user_orders_no_orders(self, base_url, auth_header):
        url = f"{base_url}/api/orders"
        response = requests.get(url, headers=auth_header)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)