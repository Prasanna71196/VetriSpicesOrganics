from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('article1/', views.article1_page, name='article1'),
    path('article2/', views.article2_page, name='article2'),
    path('contact/', views.contact_page, name='contact_page'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('products/', views.product_list, name='product_list'),
    path('products/<slug:slug>/', views.product_detail, name='product_detail'),
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('cart-summary/', views.cart_summary, name='cart_summary'),
    path('cart/', views.cart, name='cart'),
    path('update-cart/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('payment-success/', views.payment_success, name='payment_success'),


]
