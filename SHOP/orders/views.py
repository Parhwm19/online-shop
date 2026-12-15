from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from . models import Order, OrderItem
from products.models import  Product
from django.contrib import messages
from django.conf import settings
from .forms import CartAddForm
from django.views import View
from . cart import Cart
import requests
import json


# Create your views here.
class CartView(View):
    def get(self, request):
        cart = Cart(request)
        return render(
            request,
            'orders/cart.html',
            {'cart':cart}
        )

class CartAddView(View):
    def post(self, request, product_id):
        cart = Cart(request)
        product = get_object_or_404(
            Product,
            id=product_id,)
        form = CartAddForm(request.POST)
        if form.is_valid():
            cart.add(
                request,
                product=product,
                quantity=form.cleaned_data['quantity'],
            )
        return redirect('orders_app:cart')

class CartRemoveView(View):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        cart = Cart(request)
        cart.remove(product)
        return redirect('orders_app:cart')

class CreateOrderView(LoginRequiredMixin, View):
    def get(self, request):
        cart = Cart(request)
        order = Order.objects.create(user=request.user)
        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                price=item['price'],
                quantity=item['quantity']
            )
        return redirect('orders_app:order_detail', order.id)

class OrderDetailView(LoginRequiredMixin, View):
    def get(self, request, order_id):
        order = get_object_or_404(
            Order,
            id=order_id
        )
        return render(
            request,
            'orders/order.html',
            {'order':order},
        )
