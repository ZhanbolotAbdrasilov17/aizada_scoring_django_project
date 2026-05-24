from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('clients/', views.client_list, name='client_list'),
    path('add-client/', views.add_client, name='add_client'),
    path('add-application/', views.add_application, name='add_application'),
    path('application/<int:application_id>/', views.application_detail, name='application_detail'),
    path('applications/', views.application_list, name='application_list'),
]