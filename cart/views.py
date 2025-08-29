"""Views for cart app."""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Product


@login_required
def cart_detail(request):
    """Display cart detail."""
    return render(request, 'cart/cart_detail.html')


@login_required
def cart_add(request, product_id):
    """Add product to cart."""
    product = get_object_or_404(Product, id=product_id)
    # TODO: Implement cart logic
    return redirect('cart:cart_detail')


@login_required
def cart_remove(request, product_id):
    """Remove product from cart."""
    product = get_object_or_404(Product, id=product_id)
    # TODO: Implement cart logic
    return redirect('cart:cart_detail')
