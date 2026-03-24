"""
Django Settings for ThriftMarketPlace Backend
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import dj_database_url
from datetime import timedelta

# ─────────────────────────────────────────────
# Load .env variables
# ─────────────────────────────────────────────
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────
# Security
# ─────────────────────────────────────────────
SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret-key")
DEBUG = os.getenv("DEBUG", "True") == "True"
ALLOWED_HOSTS = ["*"]

# ─────────────────────────────────────────────
# Installed Apps
# Think of these as "plugins" Django loads.
# ─────────────────────────────────────────────
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party
    "rest_framework",           # Django REST Framework — lets us build APIs
    "corsheaders",              # Handles CORS (allows React Native to call this API)
    # Our apps
    "users",
    "products",
    "payments",
]

# ─────────────────────────────────────────────
# Middleware
# These run on every request/response (like Express middleware)
# ─────────────────────────────────────────────
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",    # Must be first for CORS to work
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "thrift_backend.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "thrift_backend.wsgi.application"

# ─────────────────────────────────────────────
# Database — Cloud PostgreSQL
# dj_database_url reads the DATABASE_URL from .env
# and converts it into Django's database config format.
# ─────────────────────────────────────────────
DATABASES = {
    "default": dj_database_url.config(
        default=os.getenv("DATABASE_URL"),
        conn_max_age=600,       # Keep connections alive for 10 minutes
        ssl_require=True,       # Most cloud providers require SSL
    )
}

# ─────────────────────────────────────────────
# Custom User Model
# We tell Django to use OUR User model instead of its built-in one.
# ─────────────────────────────────────────────
AUTH_USER_MODEL = "users.User"

# ─────────────────────────────────────────────
# Django REST Framework Settings
# ─────────────────────────────────────────────
REST_FRAMEWORK = {
    # All endpoints require a valid JWT by default
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    # But we can override this per-view (e.g. login/register are public)
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticated",
    ),
}

# ─────────────────────────────────────────────
# JWT Settings (equivalent to your jsonwebtoken config)
# ─────────────────────────────────────────────
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(days=7),     # Same as "7d" in your Node.js code
    "REFRESH_TOKEN_LIFETIME": timedelta(days=30),
    "AUTH_HEADER_TYPES": ("Bearer",),               # Expects: Authorization: Bearer <token>
    "SIGNING_KEY": os.getenv("JWT_SECRET"),
}

# ─────────────────────────────────────────────
# CORS Settings
# Allows your React Native app to call this API
# ─────────────────────────────────────────────
CORS_ALLOW_ALL_ORIGINS = True   # In production, list specific origins instead

# ─────────────────────────────────────────────
# Stripe
# ─────────────────────────────────────────────
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY")

# ─────────────────────────────────────────────
# Internationalisation
# ─────────────────────────────────────────────
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
