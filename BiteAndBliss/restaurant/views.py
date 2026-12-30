
from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from .models import Dish, Order, OrderItem


def home(request):

    query = request.GET.get('q', '').strip()

    dishes = Dish.objects.filter(available=True)

    if query:
        dishes = dishes.filter(name__icontains=query) | dishes.filter(
            description__icontains=query
        )

    return render(request, 'restaurant/index.html', {
        'dishes': dishes,
        'query': query
    })


def add_to_cart(request, dish_id):

    if request.method == 'POST':

        dish = get_object_or_404(
            Dish,
            id=dish_id,
            available=True
        )

        cart = request.session.get('cart', {})

        dish_id = str(dish.id)

        cart[dish_id] = cart.get(dish_id, 0) + 1

        request.session['cart'] = cart

        messages.success(request, f'{dish.name} added to cart!')

    return redirect('home')


def cart(request):

    cart_items = request.session.get('cart', {})

    dishes = Dish.objects.filter(
        id__in=cart_items.keys(),
        available=True
    )

    items = []
    total = Decimal('0.00')

    for dish in dishes:

        quantity = cart_items[str(dish.id)]

        subtotal = dish.price * quantity

        items.append({
            'dish': dish,
            'quantity': quantity,
            'subtotal': subtotal
        })

        total += subtotal

    return render(request, 'restaurant/cart.html', {
        'items': items,
        'total': total
    })


def remove_from_cart(request, dish_id):

    if request.method == 'POST':

        cart = request.session.get('cart', {})

        cart.pop(str(dish_id), None)

        request.session['cart'] = cart

    return redirect('cart')


def place_order(request):

    if request.method != 'POST':
        return redirect('cart')

    cart_items = request.session.get('cart', {})

    if not cart_items:
        messages.error(request, 'Your cart is empty.')
        return redirect('cart')

    customer_name = request.POST.get('customer_name', '').strip()
    email = request.POST.get('email', '').strip()
    phone = request.POST.get('phone', '').strip()
    address = request.POST.get('address', '').strip()

    if not all([customer_name, email, phone, address]):
        messages.error(request, 'Please fill in all customer details.')
        return redirect('cart')

    if len(phone) > 15:
        messages.error(request, 'Phone number is too long.')
        return redirect('cart')

    with transaction.atomic():

        dishes = list(
            Dish.objects.filter(
                id__in=cart_items.keys(),
                available=True
            )
        )

        if len(dishes) != len(cart_items):
            messages.error(
                request,
                'Some dishes are unavailable. Please check your cart.'
            )
            return redirect('cart')

        total = sum(
            (dish.price * cart_items[str(dish.id)] for dish in dishes),
            Decimal('0.00')
        )

        order = Order.objects.create(
            customer_name=customer_name,
            email=email,
            phone=phone,
            address=address,
            total_amount=total
        )

        for dish in dishes:

            OrderItem.objects.create(
                order=order,
                dish=dish,
                quantity=cart_items[str(dish.id)],
                price=dish.price
            )

    request.session['cart'] = {}

    return redirect('order_success', order_id=order.id)


def order_success(request, order_id):

    order = get_object_or_404(Order, id=order_id)

    return render(request, 'restaurant/order_success.html', {
        'order': order
    })
