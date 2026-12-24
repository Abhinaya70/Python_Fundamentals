
import requests
from django.conf import settings


def get_external_users():

    url = settings.EXTERNAL_USERS_API_URL

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        data = response.json()

        if not isinstance(data, list) or not data:
            return None

        required_fields = ["id", "name", "username", "email"]

        for user in data:
            if not isinstance(user, dict):
                return None

            if not all(field in user for field in required_fields):
                return None

        return data

    except requests.exceptions.RequestException:
        return None
