import random
import string

import requests

from data import ApiUrls


def random_string(length=10):
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))


def create_user():
    # регистрируем через API, чтобы не тратить время на форму
    payload = {
        "email": f"burger_ui_{random_string()}@yandex.ru",
        "password": random_string(12),
        "name": f"User {random_string(5)}",
    }
    response = requests.post(ApiUrls.REGISTER, json=payload)
    payload["access_token"] = response.json()["accessToken"]
    return payload


def delete_user(access_token):
    requests.delete(ApiUrls.USER, headers={"Authorization": access_token})
