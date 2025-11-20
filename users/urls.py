from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='home'),
    path('profile/<str:user_id>/', userProfile, name='user_profile'),
    path('register/', user_register, name='user_register'),
    path('login-user/', loginuser, name='login_user'),
    path('logout/', logoutuser, name='logoutuser'),

    path('send-message/<str:recipient_id>/', createmessage, name='createmessage'),
    path('view-message/', viewmessage, name='viewmessage'),

]