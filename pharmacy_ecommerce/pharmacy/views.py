from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg, Count
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView
from django.contrib.auth.models import User
from decimal import Decimal

from .models import (
    Category, Product, Customer, Cart, Order, OrderItem, 
    Prescription, Review, Coupon
)
from .forms import CustomerRegistrationForm, PrescriptionForm, ReviewForm


def home(request):
    """Home page with featured products and categories"""
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:8]
    categories = Category.objects.filter(is_active=True)[:6]
    latest_products = Product.objects.filter(is_active=True).order_by('-created_at')[:8]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'latest_products': latest_products,
    }
    return render(request, 'pharmacy/home.html', context)


class ProductListView(ListView):
    """Product listing page with filtering and search"""
    model = Product
    template_name = 'pharmacy/products.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True).select_related('category')
        
        # Search functionality
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(manufacturer__icontains=search_query)
            )
        
        # Category filter
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.filter(is_active=True)
        context['search_query'] = self.request.GET.get('search', '')
        return context


class ProductDetailView(DetailView):
    """Product detail page"""
    model = Product
    template_name = 'pharmacy/product_detail.html'
    context_object_name = 'product'
    slug_field = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.get_object()
        
        # Get reviews
        reviews = product.reviews.all().order_by('-created_at')[:5]
        context['reviews'] = reviews
        
        # Calculate average rating
        avg_rating = product.reviews.aggregate(avg_rating=Avg('rating'))['avg_rating']
        context['avg_rating'] = round(avg_rating, 1) if avg_rating else 0
        
        # Related products
        context['related_products'] = Product.objects.filter(
            category=product.category,
            is_active=True
        ).exclude(id=product.id)[:4]
        
        return context


@login_required
def add_to_cart(request, product_id):
    """Add product to cart"""
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id, is_active=True)
        customer, created = Customer.objects.get_or_create(user=request.user)
        quantity = int(request.POST.get('quantity', 1))
        
        cart_item, created = Cart.objects.get_or_create(
            customer=customer,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        
        messages.success(request, f'{product.name} added to cart!')
        return redirect('cart')
    
    return redirect('products')


@login_required
def cart(request):
    """Shopping cart page"""
    customer, created = Customer.objects.get_or_create(user=request.user)
    cart_items = Cart.objects.filter(customer=customer).select_related('product')
    
    total_amount = sum(item.total_price for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'total_amount': total_amount,
    }
    return render(request, 'pharmacy/cart.html', context)


@login_required
def checkout(request):
    """Checkout page"""
    customer, created = Customer.objects.get_or_create(user=request.user)
    cart_items = Cart.objects.filter(customer=customer).select_related('product')
    
    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')
    
    subtotal = sum(item.total_price for item in cart_items)
    tax_amount = subtotal * Decimal('0.08')  # 8% tax
    shipping_cost = Decimal('5.99') if subtotal < 50 else Decimal('0.00')
    total_amount = subtotal + tax_amount + shipping_cost
    
    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'tax_amount': tax_amount,
        'shipping_cost': shipping_cost,
        'total_amount': total_amount,
    }
    return render(request, 'pharmacy/checkout.html', context)


def register(request):
    """User registration"""
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Customer.objects.create(
                user=user,
                phone_number=form.cleaned_data.get('phone_number', ''),
                address=form.cleaned_data.get('address', ''),
                city=form.cleaned_data.get('city', ''),
                state=form.cleaned_data.get('state', ''),
                postal_code=form.cleaned_data.get('postal_code', ''),
            )
            messages.success(request, 'Account created successfully!')
            return redirect('login')
    else:
        form = CustomerRegistrationForm()
    
    return render(request, 'pharmacy/register.html', {'form': form})
