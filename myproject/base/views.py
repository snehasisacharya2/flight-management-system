from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from .forms import BookingForm
from .models import Flight, Booking

# Create your views here.

def home(request):
    flights = Flight.objects.all()
    return render(request, 'home.html', {'flights': flights})


def booking_page(request):
    flights = Flight.objects.all()
    return render(request, 'booking_page.html', {'flights': flights})


@login_required(login_url='login')
def booking(request, pk):
    flight = get_object_or_404(Flight, pk=pk)
    form = BookingForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        reservation = form.save(commit=False)
        reservation.flight = flight
        reservation.owner = request.user
        reservation.save()
        return redirect('history')

    return render(request, 'booking.html', {'flight': flight, 'form': form})


@login_required(login_url='login')
def history(request):
    bookings = Booking.objects.filter(owner=request.user).select_related('flight')
    return render(request, 'history.html', {'bookings': bookings})


def support(request):
    return render(request, 'support.html')


def about(request):
    return render(request, 'about.html')
