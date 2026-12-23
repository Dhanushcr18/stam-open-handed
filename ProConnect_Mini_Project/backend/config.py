"""Flask backend configuration for ProConnect."""

import os
from datetime import timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "proconnect.db"


class Config:
    """Application configuration settings."""

    SECRET_KEY = os.getenv("PROCONNECT_SECRET_KEY", "proconnect-dev-secret-key-2026")
    JWT_SECRET_KEY = os.getenv("PROCONNECT_JWT_SECRET", "proconnect-jwt-secret-key-2026")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DB_PATH}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CORS_HEADERS = "Content-Type"
