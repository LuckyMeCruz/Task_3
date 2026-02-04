from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('edit-about/', views.edit_about, name='edit_about'),
    path('skill/add/', views.add_skill, name='add_skill'),
    path('skill/edit/<int:pk>/', views.edit_skill, name='edit_skill'),
    path('skill/delete/<int:pk>/', views.delete_skill, name='delete_skill'),
    path('project/add/', views.add_project, name='add_project'),
    path('project/edit/<int:pk>/', views.edit_project, name='edit_project'),
    path('project/delete/<int:pk>/', views.delete_project, name='delete_project'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),
]
