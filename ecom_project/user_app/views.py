from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required 
from django.contrib import messages 
from django.http import HttpResponse
from django.shortcuts import render
from .forms import *
from admin_app .models import *

def Register_user(request):
    form = RegisterForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            confirm_password = form.cleaned_data['confirm_password']
            phone=form.cleaned_data['phone']
            address=form.cleaned_data['address']


            if password != confirm_password:
                return render(request, 'register_user.html', {'form': form, 'error': 'Passwords do not match!'})

            if User.objects.filter(username=username).exists():
                return render(request, 'register_user.html', {'form': form, 'error': 'Username already taken!'})

            if User.objects.filter(email=email).exists():
                return render(request, 'register_user.html', {'form': form, 'error': 'Email already registered!'})
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            # messages.success(request, "Registration successful. Please log in.")
            # return redirect('login_user')  # Make sure this URL exists

    return render(request, 'register_user.html', {'form': form})
def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard1')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')

   

@login_required(login_url='login_user')
def dashboard1(request):
    return render(request,'dashboard.html')

def logout_user(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login_user')

def add_cart(request):
    if request.method == "POST":
        form = AddCartForm(request.POST)
        if form.is_valid():
            product_name = form.cleaned_data['name']
            try:
                product = ProductTable.objects.get(name=product_name)
            except ProductTable.DoesNotExist:
                form.add_error('name', 'Product not found.')
                return render(request, 'add_cart.html', {'form': form})

            cart = request.session.get('cart', {})
            if not isinstance(cart, dict):
                cart = {}

            product_id = str(product.id)
            cart[product_id] = cart.get(product_id, 0) + 1

            request.session['cart'] = cart
            return redirect('view_cart')
    else:
        form = AddCartForm()

    return render(request, 'add_cart.html', {'form': form})

def view_cart(request):
    cart = request.session.get('cart', {})
    if not isinstance(cart, dict):
        cart = {}

    product_ids = list(cart.keys())
    products = ProductTable.objects.filter(id__in=product_ids)

    cart_items = []
    for product in products:
        quantity = cart.get(str(product.id), 0)
        cart_items.append({
            'product': product,
            'quantity': quantity
        })

    return render(request, 'cart.html', {'cart_items': cart_items})
def remove_cart_item(request, id):
    cart = request.session.get('cart', {})
    if not isinstance(cart, dict):
        cart = {}

    product_id = str(id)
    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart
    return redirect('view_cart')

def view_profile(request):
    user_id = request.session.get('user_id')
    user = User.objects.get(id=request.user.id)
    return render(request, 'user_profile.html', {'user': user})

def update_profile(request):
    user_id = request.session.get('user_id')
    user = User.objects.get(id=request.user.id)
    if request.method == "POST":
        user.email = request.POST['email']
        user.save()
        return redirect('view_profile')
    return render(request, 'update_profile.html', {'user': user})