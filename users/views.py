"""Views for users app."""

from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def profile(request):
    """User profile view."""
    return render(request, 'users/profile.html')
