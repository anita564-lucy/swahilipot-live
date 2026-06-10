from django.urls import path
from . import views

app_name = 'qa'
urlpatterns = [
    path('', views.host_dashboard, name='dashboard'),
    path('launch/', views.launch_question, name='launch'),
    path('caller/add/', views.log_caller, name='log_caller'),
    path('caller/delete/', views.delete_caller, name='delete_caller'),
    path('history/', views.question_history, name='history'),
]
