from django.urls import path
from . import views

app_name = 'scheduling'

urlpatterns = [
    path('', views.TripListView.as_view(), name='list'),
    path('create/', views.TripCreateView.as_view(), name='create'),
    path('<int:pk>/', views.TripDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.TripUpdateView.as_view(), name='edit'),
    path('<int:pk>/status/', views.TripStatusUpdateView.as_view(), name='status'),
    path('<int:pk>/delete/', views.TripDeleteView.as_view(), name='delete'),
]
