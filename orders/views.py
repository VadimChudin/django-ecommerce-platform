"""Views for orders app."""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


@login_required
def order_create(request):
    """Create new order."""
    return render(request, 'orders/order_create.html')


def admin_order_detail(request, order_id):
    """Admin order detail view."""
    return render(request, 'orders/admin_order_detail.html')
