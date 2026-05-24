from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Product, Order


def home(request):

    products = Product.objects.all()

    return render(request, 'index.html', {
        'products': products
    })


def product_detail(request, id):

    product = Product.objects.get(id=id)

    return render(request, 'product.html', {
        'product': product
    })


def add_to_cart(request, id):

    cart = request.session.get('cart')

    if not cart:

        cart = {}

    id = str(id)

    if id in cart:

        cart[id] += 1

    else:

        cart[id] = 1

    request.session['cart'] = cart

    return redirect('/cart')


def cart(request):

    cart = request.session.get('cart', {})

    ids = cart.keys()

    products = Product.objects.filter(id__in=ids)

    cart_items = []

    total = 0

    for product in products:

        quantity = cart[str(product.id)]

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


def remove_from_cart(request, id):

    cart = request.session.get('cart', {})

    id = str(id)

    if id in cart:

        del cart[id]

    request.session['cart'] = cart

    return redirect('/cart')


def signup(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:

            User.objects.create_user(
                username=username,
                password=password
            )

            return redirect('/login')

        except:

            return render(request, 'signup.html', {
                'error': 'Username already exists'
            })

    return render(request, 'signup.html')


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/')

    return render(request, 'login.html')


def user_logout(request):

    logout(request)

    return redirect('/')


def checkout(request):

    message = ""

    if request.method == 'POST':

        address = request.POST.get('address')

        cart = request.session.get('cart', {})

        ids = cart.keys()

        products = Product.objects.filter(id__in=ids)

        for product in products:

            quantity = cart[str(product.id)]

            Order.objects.create(

                product_name=product.name,

                product_price=product.price,

                quantity=quantity,

                address=address

            )

        request.session['cart'] = {}

        message = "Order placed successfully"

    return render(request, 'checkout.html', {
        'message': message
    })