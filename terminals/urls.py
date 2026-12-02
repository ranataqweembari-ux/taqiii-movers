from django.urls import path
from . import views

app_name = 'terminals'

urlpatterns = [
    path('', views.TerminalListView.as_view(), name='list'),
    path('create/', views.TerminalCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', views.TerminalUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', views.TerminalDeleteView.as_view(), name='delete'),
]
