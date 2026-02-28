from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='templates/app/home'),
    path('', views.chat_response, name='chat_response'),
]