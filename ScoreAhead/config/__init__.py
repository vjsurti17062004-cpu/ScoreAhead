import os
import secrets

class Config:
    BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
    os.makedirs(INSTANCE_DIR, exist_ok=True)

    SECRET_KEY = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    ENABLE_DEMO_LOGIN = os.environ.get("ENABLE_DEMO_LOGIN", "false").lower() == "true"
    ENABLE_LANGUAGE_SWITCHER = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(INSTANCE_DIR, "scoreahead.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Enhanced Web Security Settings
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE", "false").lower() == "true"
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB limit prevents DoS payload attacks

    SAVED_MODELS_DIR = os.path.join(BASE_DIR, "saved_models")
    DATASET_DIR = os.path.join(BASE_DIR, "dataset")
