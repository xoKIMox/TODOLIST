from django.contrib import admin
from django.urls import  path
from users.views import home, register , login, logout

urlpatterns = [
    
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('logout/', logout, name='logout'),
]
