"""
Products Model — equivalent to models/Product.js

Your Mongoose schema fields mapped to Django/PostgreSQL:

  Mongoose                    Django (PostgreSQL column type)
  ──────────────────────────────────────────────────────────
  title:       String       → CharField         (VARCHAR)
  description: String       → TextField         (TEXT)
  price:       Number       → DecimalField      (NUMERIC)
  image:       String       → URLField          (VARCHAR)
  images:      [String]     → JSONField         (JSONB — stores a list of URLs)
  category:    String       → CharField         (VARCHAR)
  condition:   String/enum  → CharField+choices (VARCHAR with validation)
  size:        String       → CharField         (VARCHAR, nullable)
  brand:       String       → CharField         (VARCHAR, nullable)
  location:    String       → CharField         (VARCHAR, nullable)
  likes:       Number       → PositiveIntField  (INTEGER)
  views:       Number       → PositiveIntField  (INTEGER)
  seller:      ObjectId ref → ForeignKey        (INTEGER — foreign key to users_user)
  timestamps   true         → auto_now_add/now  (TIMESTAMP)
"""

from django.db import models
from django.conf import settings


class Product(models.Model):

    # ── Condition choices (equivalent to Mongoose enum) ──────────────
    CONDITION_CHOICES = [
        ("New",       "New"),
        ("Like New",  "Like New"),
        ("Very Good", "Very Good"),
        ("Good",      "Good"),
        ("Fair",      "Fair"),
    ]

    # ── Fields ───────────────────────────────────────────────────────
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    # Main thumbnail image URL
    image = models.URLField(max_length=500)

    # Multiple image URLs stored as a JSON list: ["url1", "url2", ...]
    # PostgreSQL stores this as JSONB — very efficient
    images = models.JSONField(default=list, blank=True)

    category = models.CharField(max_length=100)

    condition = models.CharField(
        max_length=20,
        choices=CONDITION_CHOICES,
        default="Good",
    )

    size = models.CharField(max_length=50, blank=True, null=True)
    brand = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)

    likes = models.PositiveIntegerField(default=0)
    views = models.PositiveIntegerField(default=0)

    # ForeignKey = like { type: mongoose.Schema.Types.ObjectId, ref: "User" }
    # on_delete=CASCADE means if user is deleted, their products are too
    # settings.AUTH_USER_MODEL points to our custom User model
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="products",
    )

    # Timestamps (equivalent to { timestamps: true })
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at"]  # Newest products first (like MongoDB default)
