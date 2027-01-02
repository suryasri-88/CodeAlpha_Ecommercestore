from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Order, OrderItem, Product


def product_list(request):
    products = Product.objects.all()
    return render(request, "store/product_list.html", {"products": products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "store/product_detail.html", {"product": product})


@require_POST
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get("cart", {})
    key = str(pk)
    if cart.get(key, 0) < product.stock:
        cart[key] = cart.get(key, 0) + 1
    request.session["cart"] = cart
    return redirect("cart")


@require_POST
def remove_from_cart(request, pk):
    cart = request.session.get("cart", {})
    cart.pop(str(pk), None)
    request.session["cart"] = cart
    return redirect("cart")


def cart_view(request):
    cart = request.session.get("cart", {})
    items = []
    total = 0
    for product in Product.objects.filter(pk__in=cart.keys()):
        quantity = cart[str(product.pk)]
        subtotal = product.price * quantity
        total += subtotal
        items.append({"product": product, "quantity": quantity, "subtotal": subtotal})
    return render(request, "store/cart.html", {"items": items, "total": total})


def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("cart")
    return render(request, "store/auth.html", {"form": form, "title": "Register"})


@login_required
def checkout(request):
    cart = request.session.get("cart", {})
    if not cart:
        return redirect("cart")
    error = ""
    if request.method == "POST":
        address = request.POST.get("address", "").strip()
        with transaction.atomic():
            products = list(Product.objects.select_for_update().filter(pk__in=cart.keys()))
            if not address:
                error = "Please enter your address."
            elif not products or any(cart[str(p.pk)] > p.stock for p in products):
                error = "Some items are no longer in stock. Please update your cart."
            else:
                order = Order.objects.create(user=request.user, address=address)
                for p in products:
                    quantity = cart[str(p.pk)]
                    OrderItem.objects.create(order=order, product=p, quantity=quantity, price=p.price)
                    p.stock -= quantity
                    p.save()
                request.session["cart"] = {}
                return render(request, "store/success.html", {"order": order})
    return render(request, "store/checkout.html", {"error": error})
