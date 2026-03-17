from django.urls import path
from . import views

urlpatterns = [
    path("", views.homepage, name='homepage'),
    path('login/', views.login, name='login'),
    path("chatGPT", views.chatGPT, name = 'chatGPT'),
    path('logout/', views.logout, name='logout')
]