from django.urls import path
from . import views

app_name = 'drivers'

urlpatterns = [
    path('', views.DriverListView.as_view(), name='list'),
    path('create/', views.DriverCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', views.DriverUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', views.DriverDeleteView.as_view(), name='delete'),
]
