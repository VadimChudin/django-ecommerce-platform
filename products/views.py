"""Views for products app."""

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Category, Product


def product_list(request):
    """Display list of products."""
    products = Product.objects.filter(available=True)
    return render(request, 'products/product_list.html', {
        'products': products
    })


def product_detail(request, id, slug):
    """Display product detail."""
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    return render(request, 'products/product_detail.html', {
        'product': product
    })


def category_detail(request, category_slug):
    """Display category detail."""
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category, available=True)
    return render(request, 'products/category_detail.html', {
        'category': category,
        'products': products
    })
