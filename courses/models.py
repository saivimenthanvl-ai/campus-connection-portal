from django.db import models
import rest_framework_simplejwt
# Create your models here.

tokens = rest_framework_simplejwt.tokens.RefreshforUser(tokens_user.jwt_authentication.user_model())

REST_FRAMEWORK = {
    AUTHENTICATION_CLASSES : [
        cors_framework_simplejwt.authentication.JWTAuthentication,
        cors_framework.sessionAuthentication
    ]
}