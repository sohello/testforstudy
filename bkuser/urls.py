from django.contrib import admin
from django.urls import path
from . import views

app_name = 'bkuser'
urlpatterns = [
    path('login/', views.bklogin, name = 'login'),
    path('register/', views.bkregister, name = 'register'),
    path('captcha/', views.send_email_captcha, name = 'captcha'),
    path('logout/', views.bklogout, name = 'logout'),
]
