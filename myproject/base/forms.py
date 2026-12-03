from django import forms

from .models import Booking


class BookingForm(forms.ModelForm):
    age = forms.IntegerField(min_value=0)

    class Meta:
        model = Booking
        fields = ("name", "email", "phone", "age")
