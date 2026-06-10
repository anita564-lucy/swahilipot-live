from django.urls import path
from . import views

app_name = 'radio'
urlpatterns = [
    path('', views.home, name='home'),
]
