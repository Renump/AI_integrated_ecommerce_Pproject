from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.utils.http import urlencode
from .models import Product, User_Admin, Cart


# ============= HOME & PRODUCTS =============
def home(request):
    return render(request, 'home.html')


def products(request):
    """Display all products with stock-based quantity dropdown."""
    products = Product.get_all_products()
    for product in products:
        product.range = range(1, product.stock + 1) if product.stock > 0 else []
    return render(request, 'product.html', {'products': products})


# ============= CART PAGE =============
@login_required(login_url='login')
def cart_page(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('product')
    total = sum(item.total_price for item in cart_items)
    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})


# ============= ADD TO CART =============
@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        qty = int(request.POST.get('quantity', 1))

        # Stock validation
        if product.stock < qty:
            messages.error(request, f"Only {product.stock} left in stock!")
            return redirect('products')

        cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)
        if created:
            cart_item.quantity = qty
        else:
            cart_item.quantity += qty
        cart_item.save()

        product.stock -= qty
        product.save()

        messages.success(request, f"Added {qty} × {product.name} to your cart 🛒")
        return redirect('cart_page')

    return redirect('products')


# ============= UPDATE & REMOVE CART ITEMS =============
@login_required(login_url='login')
def update_cart(request, cart_id, action):
    """Increase or decrease quantity in cart"""
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    product = cart_item.product

    if action == "increase":
        if product.stock > 0:
            cart_item.quantity += 1
            product.stock -= 1
        else:
            messages.error(request, f"Only {product.stock} left in stock!")
    elif action == "decrease":
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            product.stock += 1
        else:
            messages.warning(request, "Quantity cannot be less than 1.")

    cart_item.save()
    product.save()
    return redirect('cart_page')


@login_required(login_url='login')
def remove_from_cart(request, cart_id):
    """Remove an item completely from cart"""
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    product = cart_item.product
    product.stock += cart_item.quantity
    product.save()
    cart_item.delete()
    messages.success(request, f"{product.name} removed from your cart.")
    return redirect('cart_page')


# ============= CHECKOUT (Buy Now) =============
@login_required(login_url='login')
def checkout(request):
    """Displays checkout summary and confirms purchase."""
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.total_price for item in cart_items)

    if not cart_items.exists():
        messages.warning(request, "Your cart is empty 🛒")
        return redirect('products')

    if request.method == "POST":
        messages.success(request, "✅ Your order has been placed successfully!")
        cart_items.delete()
        return redirect('products')

    return render(request, 'checkout.html', {'cart_items': cart_items, 'total': total})



# ============= PAYMENT (Simulated Buy Now Confirmation) =============
@login_required(login_url='login')
def payment(request):
    """Simulates a payment page after checkout."""
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.total_price for item in cart_items)

    # 🛒 If cart is empty
    if not cart_items.exists():
        messages.warning(request, "Your cart is empty 🛒")
        return redirect('products')

    # 💳 When user submits payment
    if request.method == "POST":
        payment_method = request.POST.get('payment_method')
        messages.success(request, f"✅ Payment successful via {payment_method}!")
        cart_items.delete()  # Empty the cart after payment
        return redirect('products')

    # 🧾 Display payment page
    return render(request, 'payment.html', {'total': total})



# ============= AUTHENTICATION =============
def signup_view(request):
    if request.method == "POST":
        username = request.POST['username'].strip()
        email = request.POST['email'].strip()
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords don't match!")
            return render(request, 'signup.html')

        if User_Admin.objects.filter(username=username).exists():
            messages.error(request, "Username taken!")
            return render(request, 'signup.html')

        user = User_Admin.objects.create_user(username=username, email=email, password=password1)
        login(request, user)
        messages.success(request, "Account created successfully 🎉")
        return redirect('home')

    return render(request, 'signup.html')


def login_view(request):
    """Handles login and redirects back to 'next' page if available."""
    next_url = request.GET.get('next', 'home')

    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect(request.POST.get('next', 'home'))
        else:
            messages.error(request, "Wrong credentials!")

    # If redirected here from a protected page
    if 'next' in request.GET:
        messages.info(request, "Please log in to continue your checkout 🛒")

    return render(request, 'login.html', {'next': next_url})


def user_page(request):
    return render(request, 'user/user_page.html')


# ============= ADMIN =============
@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('home')
    products = Product.objects.all()
    return render(request, 'admin/admin_dashboard.html', {'products': products})


@login_required
def add_product(request):
    if not request.user.is_superuser:
        return redirect('home')

    if request.method == "POST":
        name = request.POST['name'].strip()
        price = request.POST['price']
        stock = request.POST.get('stock', '1')
        description = request.POST.get('description', '')
        image = request.FILES['image']

        Product.objects.create(
            name=name,
            price=int(price),
            stock=int(stock),
            description=description,
            image=image
        )
        messages.success(request, f"ADDED: {name} × {stock} units in stock!")
        return redirect('admin_dashboard')
    return redirect('admin_dashboard')
