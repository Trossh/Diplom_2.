import requests
import allure


@allure.feature("Order Creation")
@allure.story("API эндпоинт /api/orders")
class TestOrderCreation:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, base_url, registered_user, auth_header, ingredients_data):
        ingredients = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
        order_data = {"ingredients": ingredients}

        url = f"{base_url}/api/orders"
        response = requests.post(url, json=order_data, headers=auth_header)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "name" in response_data
        assert "order" in response_data
        assert "number" in response_data["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, base_url, ingredients_data):
        ingredients = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
        order_data = {"ingredients": ingredients}

        url = f"{base_url}/api/orders"
        response = requests.post(url, json=order_data)

        # API позволяет создавать заказы без авторизации и возвращает 200
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "order" in response_data
        assert "number" in response_data["order"]

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, base_url, auth_header):
        order_data = {"ingredients": []}

        url = f"{base_url}/api/orders"
        response = requests.post(url, json=order_data, headers=auth_header)

        assert response.status_code == 400
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredient_hash(self, base_url, auth_header):
        invalid_ingredients = ["invalid_hash_1", "invalid_hash_2"]
        order_data = {"ingredients": invalid_ingredients}

        url = f"{base_url}/api/orders"
        response = requests.post(url, json=order_data, headers=auth_header)

        assert response.status_code == 500

    @allure.title("Создание заказа с одним ингредиентом")
    def test_create_order_with_single_ingredient(self, base_url, auth_header, ingredients_data):
        single_ingredient = [ingredients_data[0]["_id"]]
        order_data = {"ingredients": single_ingredient}

        url = f"{base_url}/api/orders"
        response = requests.post(url, json=order_data, headers=auth_header)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True