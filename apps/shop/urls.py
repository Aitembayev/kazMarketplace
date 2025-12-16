from django.urls import path
from . import views

app_name = "shop"

urlpatterns = [
    path("", views.home, name="home"),

    # product detail
    path("product/<int:pk>/", views.product_detail, name="product_detail"),

    # cart actions
    path("add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/", views.cart, name="cart"),
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/qty/<int:item_id>/<str:action>/", views.qty_change, name="qty_change"),
]
