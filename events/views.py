from django.shortcuts import redirect, render

from .forms import RegistrationForm


def home(request):
    return render(request, "events/home.html")


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save()
            request.session["registered_name"] = registration.full_name
            return redirect("success")
    else:
        form = RegistrationForm()

    return render(request, "events/register.html", {"form": form})


def success(request):
    name = request.session.pop("registered_name", None)
    if name is None:
        return redirect("home")
    return render(request, "events/success.html", {"name": name})
