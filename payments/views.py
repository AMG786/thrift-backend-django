"""
Payments View — equivalent to controllers/paymentController.js

Node.js:
  const stripe = new Stripe(process.env.STRIPE_SECRET_KEY)

  exports.createPaymentIntent = async (req, res) => {
    const { amount } = req.body
    const paymentIntent = await stripe.paymentIntents.create({
      amount,
      currency: "usd",
      automatic_payment_methods: { enabled: true }
    })
    res.json({ clientSecret: paymentIntent.client_secret })
  }
"""

import stripe
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

# Load the Stripe secret key from settings (which reads it from .env)
stripe.api_key = settings.STRIPE_SECRET_KEY


# ─────────────────────────────────────────────────────────
# POST /api/payments/create-payment-intent/
# ─────────────────────────────────────────────────────────
class CreatePaymentIntentView(APIView):
    """
    Creates a Stripe PaymentIntent and returns the clientSecret
    so the React Native app can complete the payment on the frontend.

    Request body:  { "amount": 5000 }   ← amount in cents (5000 = $50.00)
    Response:      { "clientSecret": "pi_xxx_secret_xxx" }
    """

    # Payment can be initiated without being logged in
    # (matches your original Node.js code which had no auth middleware)
    permission_classes = [AllowAny]

    def post(self, request):
        amount = request.data.get("amount")

        if not amount:
            return Response(
                {"message": "Amount is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Identical to your Node.js stripe.paymentIntents.create(...)
            payment_intent = stripe.PaymentIntent.create(
                amount=int(amount),
                currency="usd",
                automatic_payment_methods={"enabled": True},
            )

            return Response(
                {"clientSecret": payment_intent.client_secret},
                status=status.HTTP_200_OK
            )

        except stripe.error.StripeError as e:
            # Catches all Stripe-specific errors (invalid key, card errors, etc.)
            return Response(
                {"message": str(e.user_message)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        except Exception as e:
            return Response(
                {"message": "Payment failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
