"""
Main URL Configuration — ThriftMarketPlace

This is like your server.js route registration:
  app.use("/api/users",    require("./routes/userRoutes"))
  app.use("/api/products", require("./routes/productRoutes"))
  app.use("/api/payments", require("./routes/paymentRoutes"))
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # ── Users ──────────────────────────────────────────
    # POST /api/users/register/
    # POST /api/users/login/
    # POST /api/users/token/refresh/
    path("api/users/", include("users.urls")),

    # ── Products ───────────────────────────────────────
    # POST   /api/products/
    # GET    /api/products/
    # GET    /api/products/<id>/
    # DELETE /api/products/<id>/
    path("api/products/", include("products.urls")),

    # ── Payments ───────────────────────────────────────
    # POST /api/payments/create-payment-intent/
    path("api/payments/", include("payments.urls")),
]
