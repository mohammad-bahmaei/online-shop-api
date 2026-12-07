from rest_framework import serializers 
from .models import CartItem, Cart
from products.serializer import ProductSerializers
from products.models import Product 


class CartItemSerializer(serializers.ModelSerializer):

    product = ProductSerializers(read_only=True)
    
    class Meta:
        model = CartItem
        fields = ["id", "product", "quantity"]


class CartSerializer(serializers.ModelSerializer):
    
    items = CartItemSerializer(many=True, read_only=True)

    class Meta:
        model = Cart
        fields = ["id", "created_at", "updated_at", "items"]

class AddToCartSerializer(serializers.Serializer):
    
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), source="product")
    quantity = serializers.IntegerField(min_value=1, default=1)

    def validate(self, attrs):
        product = attrs["product"]

        if not product.is_active:
            raise serializers.ValidationError(
                {"product_id": "این محصول در حال حاظر قابل خرید نیست"}
            )
        return attrs


class UpdateCartItemSerializer(serializers.ModelSerializer):
    quantity = serializers.IntegerField(min_value=1)

    class Meta:
        model = CartItem
        fields = ["quantity"]

        def validate_quantity(self, value):
            product = self.instance.product

            if value > product.stock:
                raise serializers.ValidationError(
                    "موجودی محصول برای این خرید کافی نیست."
                )
            
            return value