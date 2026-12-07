import os
from flask import Flask
from dotenv import load_dotenv

from src.config.config import Development, Production


from database.db import init_db
from src.app import main
from src.auth.auth import auth_bp

load_dotenv()

def create_app():
    CONFIGS = {
        "development": Development,
        "production": Production,
    }

    environment = os.getenv("CONFIG", "development").lower()
    if environment not in CONFIGS:
        raise RuntimeError("CONFIG must be 'development' or 'production'")


    app = Flask(__name__)
    app.config.from_object(CONFIGS[environment])

    app.register_blueprint(main)
    app.register_blueprint(auth_bp)

    init_db()

    if environment == "production" and not app.config["SECRET_KEY"]:
        raise RuntimeError("Set SECRET_KEY in the production environment")

    return app
    # Register blueprints and initialize the database after configuration.