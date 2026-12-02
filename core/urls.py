from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('search/', views.GlobalSearchView.as_view(), name='global_search'),
    path('activity-logs/', views.ActivityLogListView.as_view(), name='activity_logs'),
    path('settings/', views.SystemSettingsView.as_view(), name='settings'),
]
