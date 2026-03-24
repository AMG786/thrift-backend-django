"""
Products Views — equivalent to controllers/productController.js

Node.js controller          →  Django view
─────────────────────────────────────────────
exports.createProduct       →  ProductListCreateView (POST)
exports.getProducts         →  ProductListCreateView (GET)
exports.getProductById      →  ProductDetailView (GET)
exports.deleteProduct       →  ProductDetailView (DELETE)
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Product
from .serializers import ProductSerializer, ProductCreateSerializer


# ─────────────────────────────────────────────────────────
# GET  /api/products/       → getProducts
# POST /api/products/       → createProduct
# ─────────────────────────────────────────────────────────
class ProductListCreateView(APIView):

    def get_permissions(self):
        """
        GET is public (no JWT needed).
        POST requires authentication.

        Equivalent to:
          router.post("/", auth, createProduct)   ← needs JWT
          router.get("/", getProducts)            ← public
        """
        if self.request.method == "POST":
            return [IsAuthenticated()]
        return [AllowAny()]

    def get(self, request):
        """
        GET /api/products/
        Returns all products with seller populated.

        Equivalent to:
          const products = await Product.find().populate("seller", "name email")
          res.json(products)
        """
        products = Product.objects.select_related("seller").all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        """
        POST /api/products/
        Creates a new product. JWT required.

        Equivalent to:
          const product = await Product.create({ ...req.body, seller: req.user })
          res.status(201).json(product)
        """
        serializer = ProductCreateSerializer(data=request.data)

        if serializer.is_valid():
            # Inject the logged-in user as the seller (from JWT token)
            # Equivalent to: seller: req.user
            product = serializer.save(seller=request.user)

            # Return the full product (with seller populated) in the response
            return Response(
                ProductSerializer(product).data,
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ─────────────────────────────────────────────────────────
# GET    /api/products/<id>/   → getProductById
# DELETE /api/products/<id>/   → deleteProduct
# ─────────────────────────────────────────────────────────
class ProductDetailView(APIView):

    def get_permissions(self):
        """
        GET is public. DELETE requires JWT.

        Equivalent to:
          router.get("/:id", getProductById)         ← public
          router.delete("/:id", auth, deleteProduct) ← needs JWT
        """
        if self.request.method == "DELETE":
            return [IsAuthenticated()]
        return [AllowAny()]

    def get_object(self, pk):
        """Helper to fetch a product by ID, returns None if not found."""
        try:
            return Product.objects.select_related("seller").get(pk=pk)
        except Product.DoesNotExist:
            return None

    def get(self, request, pk):
        """
        GET /api/products/<id>/
        Returns a single product with seller name populated.

        Equivalent to:
          const product = await Product.findById(req.params.id).populate("seller", "name")
          res.json(product)
        """
        product = self.get_object(pk)
        if not product:
            return Response(
                {"message": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    def delete(self, request, pk):
        """
        DELETE /api/products/<id>/
        Deletes a product. JWT required.

        Equivalent to:
          await Product.findByIdAndDelete(req.params.id)
          res.json({ message: "Product deleted" })
        """
        product = self.get_object(pk)
        if not product:
            return Response(
                {"message": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        product.delete()
        return Response({"message": "Product deleted"}, status=status.HTTP_200_OK)
