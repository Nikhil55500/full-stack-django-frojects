# file: myFoodsApp/views.py , (CHECK db.sqlite3 file and also its content ==> more detail)
from decimal import Decimal
from django.shortcuts import render, redirect
from django.views.generic import ListView, TemplateView
from .models import Starter, MainCourse, Dessert
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

class StarterListView(ListView):
    model = Starter
    template_name = 'starters.html'
    context_object_name = 'starters'

class MainCourseListView(ListView):
    model = MainCourse
    template_name = 'main_courses.html'
    context_object_name = 'main_courses'

class DessertListView(ListView):
    model = Dessert
    template_name = 'desserts.html'
    context_object_name = 'desserts'

class CartView(TemplateView):
    template_name = 'mycart.html'
    
# NAVIGATION BAR THINGS 
class HomeView(TemplateView):
    template_name = 'home.html'

class AboutView(TemplateView):
    template_name = 'about.html'

class ContactView(TemplateView):
    template_name = 'contact.html'    
    
class RegisterView(TemplateView):
    template_name = 'register.html'

class LoginView(TemplateView):
    template_name = 'login.html'    
    
@csrf_exempt
def add_to_cart(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        product_id = data['product_id']
        cart = request.session.get('cart', {})
        if product_id in cart:
            cart[product_id] += 1
        else:
            cart[product_id] = 1
        request.session['cart'] = cart
        return JsonResponse({'message': 'Item added to cart'})

@csrf_exempt
def update_cart(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        product_id = data['product_id']
        delta = data['delta']
        cart = request.session.get('cart', {})
        if product_id in cart:
            cart[product_id] += delta
            if cart[product_id] <= 0:
                del cart[product_id]
            request.session['cart'] = cart
        return JsonResponse({'reload': True})

@csrf_exempt
def clear_cart(request):
    if request.method == 'POST':
        request.session['cart'] = {}
        print("Cart cleared in session")  # Log for debugging
        return JsonResponse({'message': 'Cart cleared'})
    
@csrf_exempt
def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    for product_id, quantity in cart.items():
        item = None
        try:
            item = Starter.objects.get(product_id=product_id)
        except Starter.DoesNotExist:
            try:
                item = MainCourse.objects.get(product_id=product_id)
            except MainCourse.DoesNotExist:
                try:
                    item = Dessert.objects.get(product_id=product_id)
                except Dessert.DoesNotExist:
                    pass
        if item:
            items.append({
                'name': item.name,
                'image': item.image.url,
                'quantity': quantity,
                'price': item.price,
                'total': item.price * quantity,
                'product_id': item.product_id,
            })
    context = {'items': items}
    return render(request, 'mycart.html', context)

@csrf_exempt
def checkout(request):
    cart = request.session.get('cart', {})
    total_bill = Decimal('0.00')  # Initialize total_bill as Decimal
    
    # Calculate total bill based on items in the cart
    for product_id, quantity in cart.items():
        item = None
        try:
            item = Starter.objects.get(product_id=product_id)
        except Starter.DoesNotExist:
            try:
                item = MainCourse.objects.get(product_id=product_id)
            except MainCourse.DoesNotExist:
                try:
                    item = Dessert.objects.get(product_id=product_id)
                except Dessert.DoesNotExist:
                    pass
        if item:
            total_bill += item.price * quantity
    
    # Apply discount if total bill is above 500
    discount = Decimal('0.00')
    if total_bill > Decimal('500.00'):
        discount = Decimal('100.00')
    
    # Calculate CGST and SGST (2.5% each)
    cgst = total_bill * Decimal('0.025')
    sgst = total_bill * Decimal('0.025')
    
    # Calculate final bill after discount and taxes
    final_bill = total_bill - discount + cgst + sgst
    
    # round-off the values up-to 2 decimal places 
    context = {
        'total_bill': total_bill.quantize(Decimal('0.01')),
        'discount': discount.quantize(Decimal('0.01')),
        'cgst': cgst.quantize(Decimal('0.01')),
        'sgst': sgst.quantize(Decimal('0.01')),
        'final_bill': final_bill.quantize(Decimal('0.01')),
    }
    return render(request, 'checkout.html', context)
