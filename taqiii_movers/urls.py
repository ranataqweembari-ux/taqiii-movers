from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', include('dashboard.urls')),
    path('accounts/', include('accounts.urls')),
    path('companies/', include('companies.urls')),
    path('fleet/', include('fleet.urls')),
    path('terminals/', include('terminals.urls')),
    path('routes/', include('routes.urls')),
    path('drivers/', include('drivers.urls')),
    path('scheduling/', include('scheduling.urls')),
    path('reports/', include('reports.urls')),
    path('core/', include('core.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'core.views.custom_404'
handler500 = 'core.views.custom_500'
