from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('booking/', booking_page, name='booking_page'),
    path('booking/<int:pk>/', booking, name='booking'),
    path('history/', history, name='history'),
    path('support/', support, name='support'),
    path('about/', about, name='about'),
]