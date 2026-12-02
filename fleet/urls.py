from django.urls import path
from . import views

app_name = 'fleet'

urlpatterns = [
    path('', views.BusListView.as_view(), name='list'),
    path('create/', views.BusCreateView.as_view(), name='create'),
    path('<int:pk>/', views.BusDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.BusUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', views.BusDeleteView.as_view(), name='delete'),
    path('seat/<int:seat_id>/toggle/', views.ToggleSeatStatusView.as_view(), name='toggle_seat'),
    path('maintenance/add/', views.MaintenanceCreateView.as_view(), name='maintenance_add'),
]
