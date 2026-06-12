from django.shortcuts import render, redirect
from .forms import EventRegistrationForm


def register(request):
    """
    Displays the event registration form (GET),
    validates and saves data (POST),
    and shows validation errors if input is invalid.
    """
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
        # If invalid, fall through — form with errors is re-rendered below
    else:
        form = EventRegistrationForm()

    return render(request, 'events/register.html', {'form': form})


def success(request):
    """Shown after a successful registration."""
    return render(request, 'events/success.html')
