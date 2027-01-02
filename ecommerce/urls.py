from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from store import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.product_list, name="product_list"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("cart/", views.cart_view, name="cart"),
    path("cart/add/<int:pk>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:pk>/", views.remove_from_cart, name="remove_from_cart"),
    path("register/", views.register, name="register"),
    path("accounts/login/", auth_views.LoginView.as_view(template_name="store/auth.html", next_page="cart", extra_context={"title": "Login"}), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="product_list"), name="logout"),
    path("checkout/", views.checkout, name="checkout"),
]
