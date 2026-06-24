from django.urls import path
from .views import RegisterView, ProfileView,ForgotPasswordView

urlpatterns = [
    path(
        "register/",
        RegisterView.as_view(),
        name="register",
    ),

    path(
        "profile/",
        ProfileView.as_view(),
        name="profile",
    ),

     path(
        "forgotpassword/",
        ForgotPasswordView.as_view()
    ),
]