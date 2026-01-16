from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Product

def home(request):
    """Homepage with category banners and featured products"""
    women_products = Product.objects.filter(category='women', is_active=True)[:8]
    men_products = Product.objects.filter(category='men', is_active=True)[:8]
    children_products = Product.objects.filter(category='children', is_active=True)[:8]
    
    context = {
        'women_products': women_products,
        'men_products': men_products,
        'children_products': children_products,
    }
    return render(request, 'products/home.html', context)

def product_list(request, category=None):
    """Product listing page with category filter"""
    products = Product.objects.filter(is_active=True)
    
    if category:
        products = products.filter(category=category)
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(sku__icontains=search_query)
        )
    
    # Category filter
    category_filter = request.GET.get('category', '')
    if category_filter:
        products = products.filter(category=category_filter)
    
    context = {
        'products': products,
        'category': category,
        'search_query': search_query,
        'category_filter': category_filter,
        'categories': Product.CATEGORY_CHOICES,
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, product_id):
    """Product detail page"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    # Get related products from same category
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'products/product_detail.html', context)
