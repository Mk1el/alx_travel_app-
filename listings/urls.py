from django.urls import path
from .views import home  # Make sure you have home() view in listings/views.py

urlpatterns = [
    path('', home, name='home'),  # This will respond at /api/listings/
]
