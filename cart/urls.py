from .views import CartView, AddToCartAPIView, RemoveFromCartAPIView, UpdateCartItemAPIView
from django.urls import path

urlpatterns = [
path("", CartView.as_view(), name="cart"),
path("add/", AddToCartAPIView.as_view(), name="add_to_cart"),
path("remove/<int:pk>/", RemoveFromCartAPIView.as_view(), name="remove_from_cart"),
path("update/<int:pk>/", UpdateCartItemAPIView.as_view(), name="update_cart_item"),
]
