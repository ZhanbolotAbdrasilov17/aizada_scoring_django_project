from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('clients/', views.client_list, name='client_list'),
    path('add-client/', views.add_client, name='add_client'),
    path('add-application/', views.add_application, name='add_application'),
    path('application/<int:application_id>/', views.application_detail, name='application_detail'),
    path('applications/', views.application_list, name='application_list'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('client/<int:client_id>/', views.client_detail, name='client_detail'),
    path('client/<int:client_id>/edit/', views.edit_client, name='edit_client'),
    path('client/<int:client_id>/delete/', views.delete_client, name='delete_client'),
]