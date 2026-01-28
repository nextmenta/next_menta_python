from django.contrib import admin
from django.urls import path, include

# Admin Site Config
admin.site.site_header = "NextMenta Administration"
admin.site.site_title = "NextMenta Admin Portal"
admin.site.index_title = "Welcome to NextMenta Portal"

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('home.urls')),
    path('services/', include('services.urls')),
    path('industries/', include('industries.urls')),
    path('insights/', include('insights.urls')),
    path('about/', include('about.urls')),
    path('careers/', include('careers.urls')),
    path('investors/', include('investors.urls')),
    path('users/', include('users.urls')),
    path('accounts/', include('allauth.urls')),
]
