# Django E-commerce Platform

A modern e-commerce platform built with Django featuring user authentication, product management, shopping cart, payment processing, and admin panel. **Now with modern, minimalist design!** ✨

## 🚀 Technologies

- **Django** - Python web framework
- **Django REST Framework** - API development
- **PostgreSQL** - Database
- **Redis** - Caching and session storage
- **Celery** - Background tasks
- **Stripe** - Payment processing
- **Bootstrap 5** - Frontend styling
- **Django Allauth** - Authentication
- **Pytest** - Testing framework
- **Font Awesome** - Icons
- **CSS3** - Modern animations and gradients

## 🎨 Design Features

- **Modern UI/UX** - Clean, minimalist design with smooth animations
- **Glassmorphism effects** - Translucent navbar with backdrop blur
- **Gradient backgrounds** - Beautiful color transitions
- **Hover animations** - Interactive card effects and button transitions
- **Responsive design** - Perfect on all devices
- **Modern typography** - System fonts
- **Smooth transitions** - CSS animations and transforms

## 📋 Features

- ✅ User registration and authentication
- ✅ Product catalog with categories
- ✅ Shopping cart functionality
- ✅ Order management
- ✅ Payment processing with Stripe
- ✅ Admin panel for product management
- ✅ REST API for mobile apps
- ✅ Search and filtering
- ✅ Email notifications
- ✅ Background task processing
- ✅ **Modern minimalist design**
- ✅ **Interactive product cards**
- ✅ **Smooth animations**

## 🛠️ Installation and Setup

1. **Clone the repository:**
```bash
git clone <repository-url>
cd django-ecommerce
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run migrations:**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create superuser:**
```bash
python manage.py createsuperuser
```

6. **Create sample data (optional):**
```bash
python manage.py create_sample_data
```

7. **Start the development server:**
```bash
python manage.py runserver
```

8. **Test the application:**
```bash
python test_django.py
python test_api.py
```

## 🌐 Access Points

- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **API Products**: http://127.0.0.1:8000/api/products/
- **API Product Detail**: http://127.0.0.1:8000/api/products/1/

## 📚 API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout

### Products
- `GET /api/products/` - List all products
- `GET /api/products/{id}/` - Get product details
- `GET /api/categories/` - List categories

### Cart
- `GET /api/cart/` - Get user cart
- `POST /api/cart/add/` - Add item to cart
- `PUT /api/cart/update/` - Update cart item
- `DELETE /api/cart/remove/` - Remove item from cart

### Orders
- `GET /api/orders/` - List user orders
- `POST /api/orders/create/` - Create new order
- `GET /api/orders/{id}/` - Get order details

## 🧪 Testing

```bash
# Run all tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage report

# Run custom test scripts
python test_django.py
python test_api.py
```

## 🏗️ Project Structure

```
ecommerce/
├── manage.py              # Django management script
├── ecommerce/             # Main project settings
├── products/              # Product management app
│   ├── management/        # Custom management commands
│   └── templates/         # Product templates
├── cart/                  # Shopping cart app
├── orders/                # Order management app
├── users/                 # User management app
├── api/                   # REST API app
├── templates/             # HTML templates
│   ├── base.html          # Modern base template
│   └── products/          # Product templates
├── static/                # Static files (CSS, JS, images)
├── media/                 # User uploaded files
├── test_django.py         # Django setup test
├── test_api.py            # API endpoints test
└── requirements.txt       # Python dependencies
```

## 🎨 Design Highlights

### Modern Design Features:
- **Glassmorphism navbar** with backdrop blur
- **Gradient backgrounds** and text effects
- **Smooth hover animations** on cards and buttons
- **Modern typography** using system fonts
- **Responsive grid layout** with Bootstrap 5
- **Interactive product cards** with overlay effects
- **Beautiful color palette** with modern gradients
- **Smooth transitions** and micro-interactions

### Sample Products:
- iPhone 15 Pro - $999.99
- MacBook Air M2 - $1,199.99
- AirPods Pro - $249.99
- Premium Denim Jacket - $89.99
- And more...

## 📸 Screenshots

- **Hero section** with gradient background and call-to-action
- **Product catalog** with modern cards and animations
- **Shopping cart** with modern interface
- **Secure checkout** with Stripe integration
- **Admin panel** for product management
- **Responsive design** for mobile devices

## 🔧 Configuration

### Environment Variables
- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode
- `DATABASE_URL` - Database connection
- `STRIPE_PUBLIC_KEY` - Stripe public key
- `STRIPE_SECRET_KEY` - Stripe secret key
- `REDIS_URL` - Redis connection

## 🚀 Deployment

The project is ready for deployment on:
- Heroku
- DigitalOcean
- AWS
- Docker containers

## 📄 License

This project is licensed under the MIT License.

## 🎯 Portfolio Project

This Django E-commerce platform demonstrates:
- **Professional Django Architecture** - Clean, scalable code structure
- **Full E-commerce Functionality** - Products, cart, orders, payments
- **REST API Development** - Modern API design with Django REST Framework
- **Authentication System** - User registration, login, profiles
- **Admin Interface** - Powerful Django admin customization
- **Testing** - Comprehensive test coverage
- **Documentation** - Professional README and code comments
- **🎨 Modern Design** - Clean, minimalist UI/UX with smooth animations
- **Responsive Layout** - Perfect on all devices and screen sizes

Perfect for showcasing both backend development skills and modern frontend design in your portfolio!
