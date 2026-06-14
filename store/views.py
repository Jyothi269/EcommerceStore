from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Order

cart = []

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'details.html', {'product': product})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)
    cart.append(product)
    return redirect('cart')

def cart_page(request):
    return render(request, 'cart.html', {'cart': cart})

def place_order(request):
    if request.method == "POST":
        customer_name = request.POST.get("customer_name")

        for product in cart:
            Order.objects.create(
                customer_name=customer_name,
                product_name=product.name,
                quantity=1
            )

        cart.clear()

        return render(request, "success.html")

    return render(request, "place_order.html")