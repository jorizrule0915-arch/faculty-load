from django.contrib import admin
from django.urls import include, path

admin.site.site_header = 'SNSU Faculty Loading — Administration'
admin.site.site_title = 'SNSU Faculty Loading'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('scheduling.urls')),
]
