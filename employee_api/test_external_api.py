
import os
import django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'employee_api.settings'
)

django.setup()

from services.external_api import get_external_users


users = get_external_users()

if users is not None:
    print("Total users:", len(users))
    print("First user:", users[0]["name"])
else:
    print("Unable to retrieve external users")
