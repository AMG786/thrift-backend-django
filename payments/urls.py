"""
Payments URLs — equivalent to routes/paymentRoutes.js

Node.js:
  router.post("/create-payment-intent", createPaymentIntent)
"""

from django.urls import path
from .views import CreatePaymentIntentView

urlpatterns = [
    # POST /api/payments/create-payment-intent/
    path("create-payment-intent/", CreatePaymentIntentView.as_view(), name="create-payment-intent"),
]
