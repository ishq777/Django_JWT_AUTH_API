from django.urls import path, include
from .views import UserRegistrationView, UserLoginView, UserProfileView, UserChangePasswordView, SendPasswordResetEmailView, UserPasswordResetView

urlpatterns = [ 

    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('changepassword/', UserChangePasswordView.as_view(), name='changepassword'),
    path('email_resetpassword/', SendPasswordResetEmailView.as_view(), name='email_resetpassword'),
    path('user_resetpassword/<uid>/<token>/', UserPasswordResetView.as_view(), name='user_resetpassword'),
    
]

