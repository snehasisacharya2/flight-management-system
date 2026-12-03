from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Booking


class BookingTests(TestCase):
    fixtures = ["demo_flights"]

    def setUp(self):
        self.user = get_user_model().objects.create_user(username="passenger")
        self.booking_url = reverse("booking", args=[1])
        self.history_url = reverse("history")
        self.details = {
            "name": "Demo Passenger",
            "email": "passenger@example.com",
            "phone": "0000000000",
            "age": 25,
        }

    def test_sign_in_required(self):
        for url in (self.booking_url, self.history_url):
            self.assertRedirects(self.client.get(url), f"{reverse('login')}?next={url}")

    def test_booking_history_is_private(self):
        self.client.force_login(self.user)
        self.assertRedirects(self.client.post(self.booking_url, self.details), self.history_url)
        self.assertEqual(Booking.objects.get().owner, self.user)
        self.assertContains(self.client.get(self.history_url), "Demo Passenger")

        other = get_user_model().objects.create_user(username="another-passenger")
        self.client.force_login(other)
        self.assertNotContains(self.client.get(self.history_url), "Demo Passenger")

    def test_invalid_booking_is_not_saved(self):
        self.client.force_login(self.user)
        response = self.client.post(self.booking_url, {**self.details, "age": -1})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Booking.objects.exists())
