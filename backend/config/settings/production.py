"""Production Django settings."""

from .base import *  # noqa: F401, F403

DEBUG = False

# Configure PostgreSQL here when deploying (e.g., via DATABASE_URL or DB_* env vars).
