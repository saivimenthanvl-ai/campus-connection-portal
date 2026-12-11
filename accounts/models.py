from django.db import models
import rest_framework_simplejwt
# Create your models here.
CORS_FRAMEWORK = {
    allowed origins : [
        "http://localhost:3000",
    ]
}

REST_FRAMEWORK = {
    AUTHENTICATION_CLASSES : [
        rest_framework_simplejwt.authentication.JWTAuthentication,,
        rest_framework.authentication.sessionauthentication
    ]
}