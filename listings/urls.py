from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'), # The Home Page
    path('booking/<int:hotel_id>/', views.booking, name='booking'), # The Booking Page
]