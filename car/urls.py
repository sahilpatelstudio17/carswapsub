from django.urls import path, include

from app import admin

urlpatterns = [
    
    path("", include("app.urls")),          # HTML views
    path("api/", include("app.api_urls")),  # API views
]
