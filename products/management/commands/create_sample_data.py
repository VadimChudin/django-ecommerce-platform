#!/usr/bin/env python
"""Django management command to create sample data."""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from products.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Create sample categories and products for testing'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create categories
        categories_data = [
            {
                'name': 'Electronics',
                'description': 'Latest electronic devices and gadgets'
            },
            {
                'name': 'Fashion',
                'description': 'Trendy clothing and accessories'
            },
            {
                'name': 'Home & Garden',
                'description': 'Everything for your home and garden'
            },
            {
                'name': 'Sports',
                'description': 'Sports equipment and activewear'
            }
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create products
        products_data = [
            {
                'name': 'iPhone 15 Pro',
                'description': 'The most advanced iPhone ever with A17 Pro chip, titanium design, and pro camera system.',
                'price': Decimal('999.99'),
                'stock': 50,
                'category': categories[0]  # Electronics
            },
            {
                'name': 'MacBook Air M2',
                'description': 'Ultra-thin laptop with incredible performance and all-day battery life.',
                'price': Decimal('1199.99'),
                'stock': 30,
                'category': categories[0]  # Electronics
            },
            {
                'name': 'AirPods Pro',
                'description': 'Active noise cancellation, spatial audio, and sweat and water resistance.',
                'price': Decimal('249.99'),
                'stock': 100,
                'category': categories[0]  # Electronics
            },
            {
                'name': 'Premium Denim Jacket',
                'description': 'Classic denim jacket with modern fit and premium quality.',
                'price': Decimal('89.99'),
                'stock': 75,
                'category': categories[1]  # Fashion
            },
            {
                'name': 'Leather Crossbody Bag',
                'description': 'Handcrafted leather bag with adjustable strap and multiple compartments.',
                'price': Decimal('129.99'),
                'stock': 40,
                'category': categories[1]  # Fashion
            },
            {
                'name': 'Smart Home Hub',
                'description': 'Control all your smart devices from one central hub.',
                'price': Decimal('199.99'),
                'stock': 25,
                'category': categories[2]  # Home & Garden
            },
            {
                'name': 'Yoga Mat Premium',
                'description': 'Non-slip yoga mat with alignment lines and carrying strap.',
                'price': Decimal('79.99'),
                'stock': 60,
                'category': categories[3]  # Sports
            },
            {
                'name': 'Wireless Headphones',
                'description': 'Over-ear headphones with noise cancellation and 30-hour battery life.',
                'price': Decimal('299.99'),
                'stock': 35,
                'category': categories[0]  # Electronics
            }
        ]

        for prod_data in products_data:
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'description': prod_data['description'],
                    'price': prod_data['price'],
                    'stock': prod_data['stock'],
                    'category': prod_data['category'],
                    'available': True
                }
            )
            if created:
                self.stdout.write(f'Created product: {product.name} - ${product.price}')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {len(categories)} categories and {len(products_data)} products!'
            )
        )
