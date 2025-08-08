from django.urls import path , include

from mystore.settings import BASE_DIR
from . import views
from django.conf import settings

from django.conf.urls.static import static
urlpatterns = [
    path('', views.index, name='home'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('add-to-cart/<slug:slug>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart_view'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('wishlist/', views.wishlist_page, name='wishlist_page'),

    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    path('contact/', views.contact_us, name='contact_us'),
    path('about/', views.about_view, name='about'),
    path('shipping/', views.shipping_view, name='shipping'),

              ] + static(settings.STATIC_URL, document_root=BASE_DIR / "assets")
