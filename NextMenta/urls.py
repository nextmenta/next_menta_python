from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('home.urls')),
    path('services/', include('services.urls')),
    path('industries/', include('industries.urls')),
    path('insights/', include('insights.urls')),
    path('about/', include('about.urls')),
    path('careers/', include('careers.urls')),
    path('investors/', include('investors.urls')),
]
