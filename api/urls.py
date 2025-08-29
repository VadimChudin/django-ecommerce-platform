"""URL patterns for API app."""

from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('products/', views.product_list_api, name='product_list_api'),
    path('products/<int:pk>/', views.product_detail_api, name='product_detail_api'),
]
