from django.urls import path
from . import views

app_name = 'shows'
urlpatterns = [
    path('', views.show_list, name='list'),
    path('<int:pk>/', views.show_detail, name='detail'),
]
