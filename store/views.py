from django.shortcuts import render , get_object_or_404 , redirect
from . import models
from .models import Category, Product , Cart, CartItem , Wishlist
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ContactForm



def index(request):
    products = models.Product.objects.all()
    return render(request, 'index.html' ,{'products':products})

def product_detail(request, slug):
    product = get_object_or_404(models.Product, slug=slug)
    return render(request, 'store/product-detail.html', {'product': product} )

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)
    return render(request, 'store/category-detail.html', {
        'category': category,
        'products': products
    })

def get_cart(request):
    session_key = request.session.session_key
    if not session_key:
        request.session.create()
    cart, created = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart

def add_to_cart(request, slug):
    product = get_object_or_404(Product, slug=slug)
    cart = get_cart(request)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()
    return redirect('cart_view')

def cart_view(request):
    cart = get_cart(request)
    return render(request, 'cart.html', {'cart': cart})


def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('cart_view')
@login_required(login_url='accounts:login')
def wishlist_page(request):
    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('product')
    return render(request, 'favorits.html', {'wishlist_items': wishlist_items})
def toggle_wishlist(request, product_id):
    product = Product.objects.get(id=product_id)
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)

    if not created:
        wishlist_item.delete()
        status = 'removed'
    else:
        status = 'added'

    return JsonResponse({'status': 'added'})

def add_to_wishlist(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'محصول پیدا نشد.'}, status=404)

    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)

    if created:
        return JsonResponse({'status': 'added'})
    else:
        return JsonResponse({'status': 'exists'})

def remove_from_wishlist(request, product_id):
    try:
        wishlist_item = Wishlist.objects.get(user=request.user, product_id=product_id)
        wishlist_item.delete()
        return JsonResponse({'status': 'removed'})
    except Wishlist.DoesNotExist:
        return JsonResponse({'status': 'not_found'})

def some_view(request):
    wishlist_count = 0
    if request.user.is_authenticated:
        wishlist_count = Wishlist.objects.filter(user=request.user).count()
    # سایر کدهای ویو...

    context = {
        # سایر متغیرها
        'wishlist_count': wishlist_count,
    }
    return render(request, 'template_name.html', context)

def contact_us(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        # پردازش فرم، مثل ذخیره در دیتابیس یا ارسال ایمیل
        messages.success(request, "پیام شما با موفقیت ارسال شد.")
        form = ContactForm()  # فرم جدید برای نمایش مجدد خالی
    return render(request, 'contact.html', {'form': form})
def about_view(request):
    return render(request, 'about.html')
def shipping_view(request):
    return render(request, 'shipping.html')
