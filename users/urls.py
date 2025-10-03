from django.contrib import admin
from django.urls import  path
from todoList import settings
from users.views import UserPasswordChangeView, UserProfileView, UserUpdateProfileView,home, register , login, logout
from django.conf.urls.static import static

urlpatterns = [
    
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('logout/', logout, name='logout'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('profile/edit', UserUpdateProfileView.as_view(), name='edit_profile'),
    path('profile/password_change/', UserPasswordChangeView.as_view(), name='password_change'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)