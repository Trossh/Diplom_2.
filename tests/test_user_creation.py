import requests
import allure
from src.helpers import generate_test_data


@allure.feature("User Creation")
@allure.story("API эндпоинт /api/auth/register")
class TestUserCreation:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, base_url, test_user_data):
        url = f"{base_url}/api/auth/register"
        response = requests.post(url, json=test_user_data)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "accessToken" in response_data
        assert "refreshToken" in response_data
        assert response_data["user"]["email"] == test_user_data["email"]
        assert response_data["user"]["name"] == test_user_data["name"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, base_url):
        # Генерируем уникальные тестовые данные
        test_data = generate_test_data()

        url = f"{base_url}/api/auth/register"

        # Первый запрос - создание пользователя (должен вернуть 200)
        first_response = requests.post(url, json=test_data)
        assert first_response.status_code == 200

        # Второй запрос - попытка создать того же пользователя (должен вернуть ошибку)
        second_response = requests.post(url, json=test_data)

        # API возвращает 403 Forbidden для существующего пользователя
        assert second_response.status_code == 403
        response_data = second_response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля email")
    def test_create_user_without_email(self, base_url, test_user_data):
        invalid_data = test_user_data.copy()
        invalid_data.pop("email")

        url = f"{base_url}/api/auth/register"
        response = requests.post(url, json=invalid_data)

        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "Email, password and name are required fields"

    @allure.title("Создание пользователя без обязательного поля password")
    def test_create_user_without_password(self, base_url, test_user_data):
        invalid_data = test_user_data.copy()
        invalid_data.pop("password")

        url = f"{base_url}/api/auth/register"
        response = requests.post(url, json=invalid_data)

        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "Email, password and name are required fields"

    @allure.title("Создание пользователя без обязательного поля name")
    def test_create_user_without_name(self, base_url, test_user_data):
        invalid_data = test_user_data.copy()
        invalid_data.pop("name")

        url = f"{base_url}/api/auth/register"
        response = requests.post(url, json=invalid_data)

        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "Email, password and name are required fields"