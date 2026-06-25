from django.urls import path
from .views import (
    RegisterView,
    ProfileView,
    ForgotPasswordView,
    ResetPasswordView,
)

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("profile/", ProfileView.as_view()),
    path("forgotpassword/", ForgotPasswordView.as_view()),
    path("resetpassword/", ResetPasswordView.as_view()),
]