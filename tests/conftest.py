import pytest
import requests
from src.helpers import generate_test_data, clear_test_data
from src.data import BASE_URL


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def test_user_data():
    return generate_test_data()


@pytest.fixture
def registered_user(base_url, test_user_data):
    register_url = f"{base_url}/api/auth/register"
    response = requests.post(register_url, json=test_user_data)

    yield {
        "email": test_user_data["email"],
        "password": test_user_data["password"],
        "name": test_user_data["name"],
        "access_token": response.json().get("accessToken", "").replace("Bearer ", ""),
        "refresh_token": response.json().get("refreshToken", "")
    }

    clear_test_data(base_url, test_user_data["email"], test_user_data["password"])


@pytest.fixture
def auth_header(registered_user):
    return {"Authorization": f"Bearer {registered_user['access_token']}"}


@pytest.fixture
def ingredients_data(base_url):
    ingredients_url = f"{base_url}/api/ingredients"
    response = requests.get(ingredients_url)
    return response.json()["data"]