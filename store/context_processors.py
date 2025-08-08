from .models import Category , Cart , Wishlist

def categories_processor(request):
    return {'categories': Category.objects.all()}
def cart_context(request):
    cart = None
    session_key = request.session.session_key

    # اگر session وجود نداشت، بساز
    if not session_key:
        request.session.create()
        session_key = request.session.session_key

    cart = Cart.objects.filter(session_key=session_key).first()

    return {'cart': cart}

def wishlist_count(request):
    if request.user.is_authenticated:
        count = Wishlist.objects.filter(user=request.user).count()
    else:
        count = 0
    return {'wishlist_count': count}