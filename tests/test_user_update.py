import requests
import allure
from src.helpers import generate_test_data


@allure.feature("User Update")
@allure.story("API эндпоинт /api/auth/user")
class TestUserUpdate:

    @allure.title("Изменение данных пользователя с авторизацией - email")
    def test_update_user_email_with_auth(self, base_url, registered_user, auth_header):
        new_email = f"updated_{registered_user['email']}"
        update_data = {"email": new_email}

        url = f"{base_url}/api/auth/user"
        response = requests.patch(url, json=update_data, headers=auth_header)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert response_data["user"]["email"] == new_email
        assert response_data["user"]["name"] == registered_user["name"]

    @allure.title("Изменение данных пользователя с авторизацией - name")
    def test_update_user_name_with_auth(self, base_url, registered_user, auth_header):
        new_name = f"Updated_{registered_user['name']}"
        update_data = {"name": new_name}

        url = f"{base_url}/api/auth/user"
        response = requests.patch(url, json=update_data, headers=auth_header)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert response_data["user"]["name"] == new_name
        assert response_data["user"]["email"] == registered_user["email"]

    @allure.title("Изменение данных пользователя с авторизацией - оба поля")
    def test_update_user_both_fields_with_auth(self, base_url, registered_user, auth_header):
        new_data = generate_test_data()
        update_data = {
            "email": new_data["email"],
            "name": new_data["name"]
        }

        url = f"{base_url}/api/auth/user"
        response = requests.patch(url, json=update_data, headers=auth_header)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert response_data["user"]["email"] == new_data["email"]
        assert response_data["user"]["name"] == new_data["name"]

    @allure.title("Изменение данных пользователя без авторизации")
    def test_update_user_without_auth(self, base_url, registered_user):
        update_data = {"name": "UnauthorizedUpdate"}

        url = f"{base_url}/api/auth/user"
        response = requests.patch(url, json=update_data)

        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "You should be authorised"

    @allure.title("Попытка изменить email на уже существующий")
    def test_update_user_existing_email(self, base_url, registered_user, auth_header):
        update_data = {"email": "test-existing@example.com"}

        url = f"{base_url}/api/auth/user"
        response = requests.patch(url, json=update_data, headers=auth_header)

        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "User with such email already exists"