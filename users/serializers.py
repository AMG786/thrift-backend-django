"""
Users Serializers

A serializer in Django REST Framework is like a translator:
  - It converts Python objects → JSON (for API responses)
  - It converts JSON → Python objects (for validating incoming data)

Think of it as the combination of:
  - Your Mongoose schema validation
  - res.json(user) in your controllers
"""

from rest_framework import serializers
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    """
    Used when a user registers.
    Accepts: { name, email, password }
    Returns: { id, name, email, created_at }
    """

    # write_only=True means password is accepted in input but NEVER sent back in response
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["id", "name", "email", "password", "created_at"]
        read_only_fields = ["id", "created_at"]

    def create(self, validated_data):
        """
        This is called when serializer.save() is used.
        Equivalent to:
          const hashedPassword = await bcrypt.hash(password, 10)
          const user = await User.create({ name, email, password: hashedPassword })
        """
        return User.objects.create_user(
            email=validated_data["email"],
            name=validated_data["name"],
            password=validated_data["password"],
        )


class UserSerializer(serializers.ModelSerializer):
    """
    Used to return user info in responses (e.g. populated seller in products).
    Never exposes the password.
    """

    class Meta:
        model = User
        fields = ["id", "name", "email"]
