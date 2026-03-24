"""
Users Model — equivalent to models/User.js

Your Mongoose schema was:
  name:     String, required
  email:    String, required, unique
  password: String, required
  timestamps: true

In Django, we extend AbstractBaseUser to get full control
over the user model, just like your custom Mongoose schema.
"""

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models


class UserManager(BaseUserManager):
    """
    This is a helper class that tells Django HOW to create users.
    We need it because we replaced the default username-based login
    with email-based login.
    """

    def create_user(self, email, name, password=None):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)  # Lowercases the domain part
        user = self.model(email=email, name=name)
        user.set_password(password)          # Hashes the password (like bcrypt.hash)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, password=None):
        """Creates an admin user for the Django admin panel."""
        user = self.create_user(email, name, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model.

    PostgreSQL table name: users_user
    Columns:
      id         → BigInt, auto-generated primary key
      name       → VARCHAR
      email      → VARCHAR, unique
      password   → VARCHAR (hashed — Django handles bcrypt automatically)
      is_active  → Boolean (needed by Django auth system)
      is_staff   → Boolean (needed for admin panel access)
      created_at → Timestamp (like Mongoose timestamps.createdAt)
      updated_at → Timestamp (like Mongoose timestamps.updatedAt)
    """

    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    # Django's auth system needs these two fields:
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    # Timestamps (equivalent to { timestamps: true } in Mongoose)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    # Use email as the login field instead of username
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    def __str__(self):
        return self.email
