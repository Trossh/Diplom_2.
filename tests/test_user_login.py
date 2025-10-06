import requests
import allure
from src.helpers import generate_test_data


@allure.feature("User Login")
@allure.story("API эндпоинт /api/auth/login")
class TestUserLogin:

    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user(self, base_url):
        # Генерируем уникальные тестовые данные
        test_data = generate_test_data()

        # Сначала регистрируем пользователя
        register_url = f"{base_url}/api/auth/register"
        register_response = requests.post(register_url, json=test_data)
        assert register_response.status_code == 200

        # Затем пытаемся залогиниться
        login_url = f"{base_url}/api/auth/login"
        login_data = {
            "email": test_data["email"],
            "password": test_data["password"]
        }
        response = requests.post(login_url, json=login_data)

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "accessToken" in response_data
        assert "refreshToken" in response_data
        assert response_data["user"]["email"] == test_data["email"]
        assert response_data["user"]["name"] == test_data["name"]

    @allure.title("Логин с неверным email")
    def test_login_with_wrong_email(self, base_url):
        # Сначала регистрируем пользователя
        test_data = generate_test_data()
        register_url = f"{base_url}/api/auth/register"
        register_response = requests.post(register_url, json=test_data)
        assert register_response.status_code == 200

        # Затем пытаемся залогиниться с неверным email
        login_url = f"{base_url}/api/auth/login"
        login_data = {
            "email": "wrong@example.com",
            "password": test_data["password"]
        }
        response = requests.post(login_url, json=login_data)

        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "email or password are incorrect"

    @allure.title("Логин с неверным паролем")
    def test_login_with_wrong_password(self, base_url):
        # Сначала регистрируем пользователя
        test_data = generate_test_data()
        register_url = f"{base_url}/api/auth/register"
        register_response = requests.post(register_url, json=test_data)
        assert register_response.status_code == 200

        # Затем пытаемся залогиниться с неверным паролем
        login_url = f"{base_url}/api/auth/login"
        login_data = {
            "email": test_data["email"],
            "password": "wrongpassword"
        }
        response = requests.post(login_url, json=login_data)

        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "email or password are incorrect"

    @allure.title("Логин без email")
    def test_login_without_email(self, base_url):
        # Сначала регистрируем пользователя
        test_data = generate_test_data()
        register_url = f"{base_url}/api/auth/register"
        register_response = requests.post(register_url, json=test_data)
        assert register_response.status_code == 200

        # Затем пытаемся залогиниться без email
        login_url = f"{base_url}/api/auth/login"
        login_data = {"password": test_data["password"]}
        response = requests.post(login_url, json=login_data)

        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "email or password are incorrect"

    @allure.title("Логин без password")
    def test_login_without_password(self, base_url):
        # Сначала регистрируем пользователя
        test_data = generate_test_data()
        register_url = f"{base_url}/api/auth/register"
        register_response = requests.post(register_url, json=test_data)
        assert register_response.status_code == 200

        # Затем пытаемся залогиниться без пароля
        login_url = f"{base_url}/api/auth/login"
        login_data = {"email": test_data["email"]}
        response = requests.post(login_url, json=login_data)

        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False
        assert response_data["message"] == "email or password are incorrect"