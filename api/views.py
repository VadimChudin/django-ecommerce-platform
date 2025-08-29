"""API views."""

from django.http import JsonResponse
from products.models import Product


def product_list_api(request):
    """API endpoint for product list."""
    products = Product.objects.filter(available=True)
    data = {
        'products': [
            {
                'id': product.id,
                'name': product.name,
                'price': str(product.price),
                'description': product.description,
            }
            for product in products
        ]
    }
    return JsonResponse(data)


def product_detail_api(request, pk):
    """API endpoint for product detail."""
    try:
        product = Product.objects.get(id=pk, available=True)
        data = {
            'id': product.id,
            'name': product.name,
            'price': str(product.price),
            'description': product.description,
            'category': product.category.name,
        }
        return JsonResponse(data)
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)
