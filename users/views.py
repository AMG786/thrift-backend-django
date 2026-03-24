"""
Users Views — equivalent to controllers/userController.js

Node.js controller          →  Django view
─────────────────────────────────────────────
exports.registerUser        →  RegisterView
exports.loginUser           →  LoginView
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

from .serializers import RegisterSerializer


def get_tokens_for_user(user):
    """
    Generates a JWT token pair for a user.

    Equivalent to your Node.js:
      const token = jwt.sign({ id: user._id }, process.env.JWT_SECRET, { expiresIn: "7d" })

    Django SimpleJWT returns both an access token (short-lived)
    and a refresh token (long-lived). We return both so your
    React Native app can refresh sessions without re-logging in.
    """
    refresh = RefreshToken.for_user(user)
    return {
        "token": str(refresh.access_token),       # Main token (7 days, set in settings.py)
        "refresh": str(refresh),                  # Used to get a new token when expired
    }


# ─────────────────────────────────────────────────────────
# POST /api/users/register/
# ─────────────────────────────────────────────────────────
class RegisterView(APIView):
    """
    Equivalent to your registerUser controller:

      const userExists = await User.findOne({ email })
      if (userExists) return res.status(400).json({ message: "User already exists" })
      const hashedPassword = await bcrypt.hash(password, 10)
      const user = await User.create({ name, email, password: hashedPassword })
      res.status(201).json(user)
    """

    permission_classes = [AllowAny]  # No JWT needed to register

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        # If email already exists or validation fails, return errors
        # e.g. { "email": ["user with this email already exists."] }
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ─────────────────────────────────────────────────────────
# POST /api/users/login/
# ─────────────────────────────────────────────────────────
class LoginView(APIView):
    """
    Equivalent to your loginUser controller:

      const user = await User.findOne({ email })
      if (!user) return res.status(400).json({ message: "Invalid credentials" })
      const isMatch = await bcrypt.compare(password, user.password)
      if (!isMatch) return res.status(400).json({ message: "Invalid credentials" })
      const token = jwt.sign({ id: user._id }, process.env.JWT_SECRET, { expiresIn: "7d" })
      res.json({ token })
    """

    permission_classes = [AllowAny]  # No JWT needed to log in

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response(
                {"message": "Email and password are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # authenticate() does User.findOne({ email }) + bcrypt.compare() in one step
        user = authenticate(request, username=email, password=password)

        if not user:
            return Response(
                {"message": "Invalid credentials"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Generate and return JWT token
        tokens = get_tokens_for_user(user)
        return Response(tokens, status=status.HTTP_200_OK)
