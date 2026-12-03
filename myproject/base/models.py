from django.db import models
from django.conf import settings

class Flight(models.Model):
    company = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    number = models.IntegerField()
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    price = models.IntegerField()

    def __str__(self):
        return self.company


class Booking(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    aadhaar = models.CharField(max_length=20)
    age = models.IntegerField()

    def __str__(self):
        return self.name
