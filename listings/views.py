from django.shortcuts import render, get_object_or_404
from .models import Hotel, Booking # Make sure you import Booking

def home(request):
    hotels = Hotel.objects.all() 
    return render(request, 'listings/home.html', {'hotels': hotels})

def booking(request, hotel_id):
    hotel = get_object_or_404(Hotel, id=hotel_id)
    
    # Check if the "Reserve Now" button was clicked
    if request.method == "POST":
        # This creates a real entry in your database for the demo
        Booking.objects.create(
            hotel=hotel,
            guest_name="Demo Guest",
            check_in="2026-02-01", 
            check_out="2026-02-05"
        )
        # We send 'success': True back to the page to show a message
        return render(request, 'listings/booking.html', {
            'hotel': hotel, 
            'success': True
        })

    return render(request, 'listings/booking.html', {'hotel': hotel})