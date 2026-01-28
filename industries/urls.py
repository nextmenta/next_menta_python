from django.urls import path
from . import views

app_name = "industries"

urlpatterns = [

    # Home
    path("", views.industries_home, name="home"),
    
    # Detail View (Dynamic)
    path("<slug:slug>/", views.industry_detail, name="detail"),
]
