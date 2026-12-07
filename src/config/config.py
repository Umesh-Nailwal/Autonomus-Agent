import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    SESSION_TYPE='filesystem'
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

class Development(Config):
    DEBUG = True
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")

class Production(Config):
    SESSION_COOKIE_SECURE = True  # Serve the app over HTTPS.