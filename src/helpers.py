import requests
import random
import string


def generate_test_data():
    random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return {
        "email": f"test_user_{random_suffix}@example.com",
        "password": f"password_{random_suffix}",
        "name": f"TestUser_{random_suffix}"
    }


def clear_test_data(base_url, email, password):
    try:
        login_url = f"{base_url}/api/auth/login"
        login_data = {"email": email, "password": password}
        login_response = requests.post(login_url, json=login_data)

        if login_response.status_code == 200:
            access_token = login_response.json()["accessToken"].replace("Bearer ", "")

            delete_url = f"{base_url}/api/auth/user"
            headers = {"Authorization": f"Bearer {access_token}"}
            requests.delete(delete_url, headers=headers)
    except:
        pass