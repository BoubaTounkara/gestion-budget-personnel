from django.urls import path
from .views import register_user, login_user, reset_request, reset_validate, reset_password

urlpatterns = [
    path('register/', register_user, name='register_user'),
    path('login/', login_user, name='login_user'),
    path('reset-request/', reset_request, name='reset_request'),
    path('reset-validate/<str:token>/', reset_validate, name='reset_validate'),
    path('reset-password/', reset_password, name='reset_password'),
    
]
