from django.core.validators import RegexValidator
from django.db import models


class Registration(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(
        max_length=20,
        validators=[
            RegexValidator(
                regex=r"^[+\d().\-\s]+$",
                message="Enter a valid phone number.",
            )
        ],
    )
    organization = models.CharField(max_length=160)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} ({self.email})"
