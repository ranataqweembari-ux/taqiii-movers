from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.ReportsHubView.as_view(), name='hub'),
    path('export/', views.ReportExportView.as_view(), name='export'),
]
