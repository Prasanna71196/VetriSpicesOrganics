from django.shortcuts import render
from .models import NavbarLink, BannerSection, SliderImage

from .models import NavbarLink, BannerSection, SliderImage, Product
from django.db.models import Min, Max

from .models import NavbarLink, BannerSection, SliderImage, Product
from .models import FooterSection, FooterContact, FooterSocialIcon
from .models import PopularProduct, DietaryProduct
 # for price filter, use min/max from variants
from django.db.models import Min, Max

def get_cart_count(request):
    cart = request.session.get("cart", {})
    return sum(cart.values())

def home(request):
    navbar_links = NavbarLink.objects.prefetch_related('dropdown_options').order_by('order')
    banner_sections = BannerSection.objects.order_by('order')
    slider_images = SliderImage.objects.order_by('order')

    products = Product.objects.prefetch_related('variants').all()
    popular_products = PopularProduct.objects.all()
    dietary_products = DietaryProduct.objects.all()
    price_range = products.aggregate(
        min_price=Min('variants__price'),
        max_price=Max('variants__price')
    )
    min_price = price_range['min_price'] or 0
    max_price = price_range['max_price'] or 0
    footer_sections = FooterSection.objects.prefetch_related('links').all()
    footer_contacts = FooterContact.objects.all()
    footer_social = FooterSocialIcon.objects.all()

    return render(request, 'main/home.html', {
        'navbar_links': navbar_links,
        'banner_sections': banner_sections,
        'slider_images': slider_images,
        'products': products,
        'min_price': int(min_price),
        'max_price': int(max_price),
        'popular_products': popular_products,
        'dietary_products': dietary_products,
        'footer_sections': footer_sections,
        'footer_contacts': footer_contacts,
        'footer_social': footer_social,
        'cart_count': get_cart_count(request),
    })

from .models import Product, NavbarLink, FooterSection, FooterContact, FooterSocialIcon

def product_list(request):
    # Optionally add filter logic here, or just display all products with relations
    products = Product.objects.prefetch_related('variants').all()
    navbar_links = NavbarLink.objects.prefetch_related('dropdown_options').order_by('order')
    footer_sections = FooterSection.objects.prefetch_related('links').all()
    footer_contacts = FooterContact.objects.all()
    footer_social = FooterSocialIcon.objects.all()
    context = {
        'navbar_links': navbar_links,
        'footer_sections': footer_sections,
        'footer_contacts': footer_contacts,
        'footer_social': footer_social,
        'products': products,
        'cart_count': get_cart_count(request),
    }
    return render(request, "main/product.html", context)


from .models import Article

def article1_page(request):
    # Replace the slug below with the actual slug of your admin-created Article
    article = Article.objects.prefetch_related('sections', 'images').get(slug='why-buy-vetri-masala')

    navbar_links = NavbarLink.objects.prefetch_related('dropdown_options').order_by('order')
    footer_sections = FooterSection.objects.prefetch_related('links').all()
    footer_contacts = FooterContact.objects.all()
    footer_social = FooterSocialIcon.objects.all()

    context = {
        'article': article,
        'navbar_links': navbar_links,
        'footer_sections': footer_sections,
        'footer_contacts': footer_contacts,
        'footer_social': footer_social,
        'cart_count': get_cart_count(request),
    }
    return render(request, 'main/article1.html', context)

from .models import Article, NavbarLink, FooterSection, FooterContact, FooterSocialIcon

def article2_page(request):
    # Use the slug you set for this article in admin (for example: 'global-spice-packaging')
    article = Article.objects.prefetch_related('sections', 'images').get(slug='global-spice-packaging')
    navbar_links = NavbarLink.objects.prefetch_related('dropdown_options').order_by('order')
    footer_sections = FooterSection.objects.prefetch_related('links').all()
    footer_contacts = FooterContact.objects.all()
    footer_social = FooterSocialIcon.objects.all()
    context = {
        'article': article,
        'navbar_links': navbar_links,
        'footer_sections': footer_sections,
        'footer_contacts': footer_contacts,
        'footer_social': footer_social,
        'cart_count': get_cart_count(request),
    }
    return render(request, 'main/article2.html', context)

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def contact_page(request):
    navbar_links = NavbarLink.objects.prefetch_related('dropdown_options').order_by('order')
    footer_sections = FooterSection.objects.prefetch_related('links').all()
    footer_contacts = FooterContact.objects.all()
    footer_social = FooterSocialIcon.objects.all()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Do something with the validated data (email or save)
            # -- email sending example (optional setup) --
            # from django.core.mail import send_mail
            # send_mail(
            #     f"[Contact] {form.cleaned_data['subject']}",
            #     form.cleaned_data['message'],
            #     form.cleaned_data['email'],
            #     ['YOUR_ADMIN_EMAIL@example.com']
            # )
            messages.success(request, "Thank you! We have received your message.")
            return redirect('contact_page')
    else:
        form = ContactForm()

    context = {
        'form': form,
        'navbar_links': navbar_links,
        'footer_sections': footer_sections,
        'footer_contacts': footer_contacts,
        'footer_social': footer_social,
        'cart_count': get_cart_count(request),
    }
    return render(request, 'main/contact.html', context)

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.shortcuts import render, redirect
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        email = request.POST['email']
        name = request.POST['name']
        password = request.POST['password1']
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered.")
            return redirect(request.META.get('HTTP_REFERER', '/'))
        user = User.objects.create_user(username=email, email=email, first_name=name, password=password)
        auth_login(request, user)
        messages.success(request, "Registration successful. Welcome!")
        return redirect('/')
    else:
        return redirect('/')

def login(request):
    if request.method == 'POST':
        email = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=email, password=password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, "Login successful.")
            return redirect('/')
        else:
            messages.error(request, "Invalid login credentials.")
            return redirect(request.META.get('HTTP_REFERER', '/'))
    else:
        return redirect('/')

def logout(request):
    auth_logout(request)
    messages.success(request, "Logged out.")
    return redirect('/')

from .models import Product, NavbarLink, FooterSection, FooterContact, FooterSocialIcon

from .models import Product, NavbarLink, FooterSection, FooterContact, FooterSocialIcon

def product_detail(request, slug):
    product = Product.objects.prefetch_related('variants').get(slug=slug)
    popular_products = PopularProduct.objects.all()
    dietary_products = DietaryProduct.objects.all()
    default_variant = product.variants.filter(is_default=True).first()
    if not default_variant:
        default_variant = product.variants.first()

    faqs = [
        {"question": "What is the shelf life of this product?",
         "answer": "This product stays fresh for up to 12 months when stored in a cool, dry place."
        },
        {"question": "Are there any additives or preservatives?",
         "answer": "No additives or preservatives are used. Our spices are 100% natural."
        },
        {"question": "Do you offer returns or refunds?",
         "answer": "Yes, please review our return policy for detailed information."
        },
    ]
    
    navbar_links = NavbarLink.objects.prefetch_related('dropdown_options').order_by('order')
    footer_sections = FooterSection.objects.prefetch_related('links').all()
    footer_contacts = FooterContact.objects.all()
    footer_social = FooterSocialIcon.objects.all()
    context = {
        'product': product,
        'default_variant': default_variant,
        'popular_products': popular_products,
        'dietary_products': dietary_products,
        'faqs': faqs,
        'navbar_links': navbar_links,
        'footer_sections': footer_sections,
        'footer_contacts': footer_contacts,
        'footer_social': footer_social,
        'cart_count': get_cart_count(request),
    }
    return render(request, 'main/product-detail.html', context)

from django.http import JsonResponse
from .models import Product

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

@csrf_exempt  # Only for local dev; use real CSRF in prod!
def add_to_cart(request):
    if request.method == "POST":
        pid = request.POST.get("product_id")
        if not pid:
            return JsonResponse({"success": False, "error": "No product id"})
        cart = request.session.get("cart", {})
        cart[pid] = cart.get(pid, 0) + 1
        request.session["cart"] = cart
        return JsonResponse({"success": True, "cart_count": sum(cart.values())})
    return JsonResponse({"success": False, "error": "Wrong method"})

def cart_summary(request):
    cart = request.session.get("cart", {})
    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)
    summary = []
    for product in products:
        summary.append({
            "name": product.name,
            "qty": cart[str(product.id)],
        })
    return JsonResponse({"summary": summary})

from .models import Product

def cart(request):
    navbar_links = NavbarLink.objects.prefetch_related('dropdown_options').order_by('order')
    footer_sections = FooterSection.objects.prefetch_related('links').all()
    footer_contacts = FooterContact.objects.all()
    footer_social = FooterSocialIcon.objects.all()
    cart = request.session.get("cart", {})
    cart_items = []
    total = 0
    products = Product.objects.filter(id__in=cart.keys()).prefetch_related('variants')
    id_to_product = {str(p.id): p for p in products}
    for pid, qty in cart.items():
        product = id_to_product.get(str(pid))
        if product:
            # Get default or first variant for image/price
            default_variant = product.variants.filter(is_default=True).first() or product.variants.first()
            price = default_variant.price if default_variant else 0
            image = default_variant.image.url if default_variant and default_variant.image else ''
            subtotal = price * qty
            total += subtotal
            cart_items.append({
                "id": product.id,
                "name": product.name,
                "image": image,
                "price": price,
                "qty": qty,
                "subtotal": subtotal,
            })
    return render(request, "main/cart.html", {
        'navbar_links': navbar_links,
        'footer_sections': footer_sections,
        'footer_contacts': footer_contacts,
        'footer_social': footer_social,
        'cart_count': get_cart_count(request),
        "cart_items": cart_items,
        "total": total,
        "cart_count": sum(cart.values())
    })


from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

@csrf_exempt  # In production, handle CSRF tokens properly!
def update_cart(request):
    if request.method == "POST":
        pid = request.POST.get("product_id")
        delta = int(request.POST.get("delta", 0))
        remove = request.POST.get("remove") == "true"
        cart = request.session.get("cart", {})
        if pid:
            if remove or (pid in cart and ((cart[pid] + delta) <= 0)):
                cart.pop(pid, None)
            else:
                cart[pid] = cart.get(pid, 0) + delta
            request.session["cart"] = cart
        return JsonResponse({"success": True, "cart_count": sum(cart.values())})
    return JsonResponse({"success": False})

import razorpay
from django.conf import settings
from django.shortcuts import render

import razorpay
from django.conf import settings
from django.shortcuts import render, redirect
from .models import Product

def checkout(request):
    # 1. Build up the order amount in INR (from cart)
    cart = request.session.get("cart", {})
    if not cart:
        return render(request, 'main/checkout.html', {"error": "Cart is empty."})

    products = Product.objects.filter(id__in=cart.keys()).prefetch_related('variants')
    total = 0
    for product in products:
        default_variant = product.variants.filter(is_default=True).first() or product.variants.first()
        price = default_variant.price if default_variant else 0
        qty = cart[str(product.id)]
        total += price * qty

    # Razorpay expects amount in paise (multiply by 100)
    total_paise = int(total * 100) if total > 0 else 100  # Don't allow 0 for Razorpay

    # 2. Create Razorpay order
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    payment = client.order.create({"amount": total_paise, "currency":"INR", "payment_capture":'1'})

    # 3. Render payment page, passing ONLY key_id to frontend for widget
    return render(request, "main/checkout.html", {
        "order_id": payment["id"],
        "amount": total,
        "razorpay_key": settings.RAZORPAY_KEY_ID,
    })


from django.http import HttpResponse

def payment_success(request):
    # Clear cart
    request.session["cart"] = {}
    return render(request, "main/payment_success.html")
