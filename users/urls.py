"""
Users URLs — equivalent to routes/userRoutes.js

Node.js:
  router.post("/register", registerUser)
  router.post("/login", loginUser)

Django maps these to class-based views instead.
The .as_view() call is just how Django converts a class into a callable view function.
"""

from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import RegisterView, LoginView

urlpatterns = [
    # POST /api/users/register/
    path("register/", RegisterView.as_view(), name="register"),

    # POST /api/users/login/
    path("login/", LoginView.as_view(), name="login"),

    # POST /api/users/token/refresh/
    # Bonus: lets your app silently refresh the JWT without re-logging in
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
