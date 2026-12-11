from django.apps import AppConfig


class AccountsConfig(AppConfig):
    name = 'accounts'

class StudentsConfig(AppConfig):
    name = 'students'

class AdminConfig(AppConfig):
    name = 'admin'

class TeachersConfig(AppConfig):
    name = 'teachers'

rest_framework_jwt.authentication = 'rest_framework.authentication'