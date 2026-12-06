from django import forms

from .models import Registration


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ["full_name", "email", "phone", "organization"]
        labels = {
            "full_name": "Full name",
            "email": "Email address",
            "phone": "Phone number",
            "organization": "College / Organization",
        }
        widgets = {
            "full_name": forms.TextInput(
                attrs={"placeholder": "Enter your full name", "autocomplete": "name"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "you@example.com", "autocomplete": "email"}
            ),
            "phone": forms.TelInput(
                attrs={"placeholder": "Enter your phone number", "autocomplete": "tel"}
            ),
            "organization": forms.TextInput(
                attrs={
                    "placeholder": "Enter your college or organization",
                    "autocomplete": "organization",
                }
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        digits = "".join(character for character in phone if character.isdigit())
        if not 10 <= len(digits) <= 15:
            raise forms.ValidationError("Enter a valid phone number.")
        return phone
