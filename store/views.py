from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

# Show product list
def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/productlist.html', {'products': products})

# Show cart page
def cart_view(request):
    # You can later add session-based cart logic here
    return render(request, 'store/cart.html')

# Add product to cart (simplified version)
def add_to_cart(request, product_id):
    # You can later store cart in session
    product = get_object_or_404(Product, id=product_id)
    # Just redirect back to product list for now
    return redirect('product_list')
