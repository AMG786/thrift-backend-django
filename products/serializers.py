"""
Products Serializers

Handles converting Product objects to/from JSON,
including populating the seller (like Mongoose's .populate("seller", "name email"))
"""

from rest_framework import serializers
from .models import Product
from users.serializers import UserSerializer


class ProductSerializer(serializers.ModelSerializer):
    """
    Full product serializer — used for GET responses.

    The seller field is "nested" — instead of just returning a seller ID,
    it returns the full seller object: { id, name, email }

    This is equivalent to:
      Product.find().populate("seller", "name email")
    """

    # This replaces the raw seller ID with a full { id, name, email } object
    seller = UserSerializer(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "title",
            "description",
            "price",
            "image",
            "images",
            "category",
            "condition",
            "size",
            "brand",
            "location",
            "likes",
            "views",
            "seller",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "seller", "likes", "views", "created_at", "updated_at"]


class ProductCreateSerializer(serializers.ModelSerializer):
    """
    Used only when CREATING a product (POST /api/products/).
    The seller is set automatically from the JWT token (req.user),
    so we don't accept it from the request body.

    Equivalent to:
      const product = await Product.create({ ...req.body, seller: req.user })
    """

    class Meta:
        model = Product
        fields = [
            "id",
            "title",
            "description",
            "price",
            "image",
            "images",
            "category",
            "condition",
            "size",
            "brand",
            "location",
        ]
        read_only_fields = ["id"]

    def create(self, validated_data):
        # seller is injected by the view, not from the request body
        return Product.objects.create(**validated_data)
