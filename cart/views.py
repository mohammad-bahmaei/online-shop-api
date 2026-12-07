from rest_framework.generics import RetrieveAPIView, DestroyAPIView, UpdateAPIView
from rest_framework.permissions import IsAuthenticated
from .models import Cart, CartItem
from .serializer import CartSerializer, AddToCartSerializer, CartItemSerializer, UpdateCartItemSerializer 
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class CartView(RetrieveAPIView):

    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        return cart


class AddToCartAPIView(APIView):
    
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AddToCartSerializer(data=request.data)
        
        serializer.is_valid(raise_exception=True)
        product = serializer.validated_data["product"]
        quantity = serializer.validated_data["quantity"]

        cart, created = Cart.objects.get_or_create(user=request.user)
        cart_Item = CartItem.objects.filter(cart=cart, product=product).first()
        current_quantity = cart_Item.quantity if cart_Item else 0

        if current_quantity + quantity > product.stock:                     #current_quantity = تعداد محصول در سبد خرید     quantity = درخواست کاربر
            return Response(
                {"error": "موجودی محصول برای این تعداد کافی نیست"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if cart_Item:
            cart_Item.quantity += quantity
            cart_Item.save()
        else:
            CartItem.objects.create(cart=cart, product=product, quantity=quantity)

        return Response(
            {"message": "محصول شما با موفقیت اضافه شد"},
            status=status.HTTP_200_OK
        )

class RemoveFromCartAPIView(DestroyAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)

class UpdateCartItemAPIView(UpdateAPIView):
    
    serializer_class = UpdateCartItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)


    