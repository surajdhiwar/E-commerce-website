from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('cart/', views.cart_view, name='cart'),  # ✅ This must match the 'cart' name in your template
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
]
