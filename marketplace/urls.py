
from django.urls import path
from .views import job_feed, register_view, login_view, logout_view

urlpatterns = [
    path('', job_feed, name='job_feed'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]
