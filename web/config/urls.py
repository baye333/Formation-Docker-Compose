from django.urls import path

from .views import health, home

urlpatterns = [
    path("", home),
    path("health/", health),
]
