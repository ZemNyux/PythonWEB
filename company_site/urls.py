from django.conf import settings
from django.contrib import admin
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf.urls.static import static
from django.urls import include, path
from django.views.generic import RedirectView
from company.views import api_company
from company.api import api_router

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/company/', api_company, name='api_company'),
    path('api/', include(api_router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),

    path('history/', RedirectView.as_view(url='/branches/history/', permanent=False)),
    path('branch/', RedirectView.as_view(url='/branches/', permanent=False)),
    path('contact/', RedirectView.as_view(url='/contacts/', permanent=False)),

    path('', include('core.urls')),
]

if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'core.views.custom_404_view'
