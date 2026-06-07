"""
Django settings for chatbot_django project.

This configuration integrates ChatterBot with Django for the
terminal-based chatbot assignment.

Author: Gaurab Karki
Course: MSCS - Advanced AI
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Base directory of the project
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Security
# ---------------------------------------------------------------------------
SECRET_KEY = 'django-insecure-chatbot-assignment-key-change-in-production'

# Debug mode enabled for development; set False in production
DEBUG = True

ALLOWED_HOSTS = ['*']

# ---------------------------------------------------------------------------
# Application definition
# ---------------------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # ChatterBot Django integration
    'chatterbot.ext.django_chatterbot',
    # Our chatbot application
    'chatbot_app',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'chatbot_django.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'chatbot_django.wsgi.application'

# ---------------------------------------------------------------------------
# Database - SQLite for simplicity in development
# ---------------------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ---------------------------------------------------------------------------
# ChatterBot configuration
# ---------------------------------------------------------------------------
CHATTERBOT = {
    # Human-readable name for the bot
    'name': 'AssignmentBot',

    # Use the BestMatch logic adapter to select the closest matching response
    'logic_adapters': [
        {
            'import_path': 'chatterbot.logic.BestMatch',
            # Minimum confidence threshold (0.0-1.0) before falling back
            'default_response': 'I am sorry, I do not understand. Could you rephrase that?',
            'maximum_similarity_threshold': 0.90,
        }
    ],
}

# ---------------------------------------------------------------------------
# Internationalization
# ---------------------------------------------------------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'America/Chicago'
USE_I18N = True
USE_TZ = True

# ---------------------------------------------------------------------------
# Static files
# ---------------------------------------------------------------------------
STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
