"""Production Django settings."""

import os

from .base import *  # noqa: F401, F403

SECRET_KEY = os.environ['DJANGO_SECRET_KEY']

DEBUG = False

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',')
    if host.strip()
]

# Configure PostgreSQL here when deploying (e.g., via DATABASE_URL or DB_* env vars).
