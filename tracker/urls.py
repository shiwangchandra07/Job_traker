from django.urls import path

from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('logout/', views.UserLogoutView.as_view(), name='logout'),
    path('application/add/', views.application_create, name='application_create'),
    path('application/<int:pk>/', views.application_detail, name='application_detail'),
    path('application/<int:pk>/edit/', views.application_update, name='application_update'),
    path('application/<int:pk>/delete/', views.application_delete, name='application_delete'),
]
