from django.test import TestCase
from django.urls import reverse

from .models import Registration


class RegistrationFlowTests(TestCase):
    def test_valid_registration_is_saved_and_shown_on_success_page(self):
        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Asha Kumar",
                "email": "asha@example.com",
                "phone": "+91 98765 43210",
                "organization": "Example College",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("success"), fetch_redirect_response=False)
        self.assertEqual(Registration.objects.count(), 1)
        self.assertContains(self.client.get(reverse("success")), "Asha Kumar")

    def test_invalid_phone_does_not_create_registration(self):
        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Asha Kumar",
                "email": "asha@example.com",
                "phone": "1234",
                "organization": "Example College",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid phone number.")
        self.assertEqual(Registration.objects.count(), 0)
