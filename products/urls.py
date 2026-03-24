"""
Products URLs — equivalent to routes/productRoutes.js

Node.js:
  router.post("/",    auth, createProduct)
  router.get("/",           getProducts)
  router.get("/:id",        getProductById)
  router.delete("/:id", auth, deleteProduct)
"""

from django.urls import path
from .views import ProductListCreateView, ProductDetailView

urlpatterns = [
    # POST /api/products/   → createProduct (auth required)
    # GET  /api/products/   → getProducts   (public)
    path("", ProductListCreateView.as_view(), name="product-list-create"),

    # GET    /api/products/<id>/  → getProductById (public)
    # DELETE /api/products/<id>/  → deleteProduct  (auth required)
    path("<int:pk>/", ProductDetailView.as_view(), name="product-detail"),
]
