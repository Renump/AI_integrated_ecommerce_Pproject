# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('user_page/', views.user_page, name='user_page'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('cart/', views.cart_page, name='cart_page'),

    path('products/', views.products, name='products'),
    path('add_product/', views.add_product, name='add_product'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),  # FIXED!
    path('update_cart/<int:cart_id>/<str:action>/', views.update_cart, name='update_cart'),
    path('remove_from_cart/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),
    
    
    # 💳 Checkout (Buy Now)
    path('checkout/', views.checkout, name='checkout'),
    path('payment/', views.payment, name='payment'),


    
]