from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView
from .views import (
    RegisterView, LoginView, LogoutView, MeView,
    PasswordResetRequestView, PasswordResetConfirmView
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="auth-register"),
    path("login/",    LoginView.as_view(),    name="auth-login"),
    path("refresh/",  TokenRefreshView.as_view(), name="auth-refresh"),
    path("verify/",   TokenVerifyView.as_view(),  name="auth-verify"),
    path("logout/",   LogoutView.as_view(),   name="auth-logout"),
    path("me/",       MeView.as_view(),       name="auth-me"),

    # Password reset
    path("password-reset/", PasswordResetRequestView.as_view(), name="password-reset"),
    path("password-reset-confirm/<uidb64>/<token>/", PasswordResetConfirmView.as_view(),
    name="password-reset-confirm"),
]
