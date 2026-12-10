import os
from flask import Flask
from pymongo import MongoClient
from dotenv import load_dotenv

from app.routes.notes import notes_bp

load_dotenv()


def create_app():
    app = Flask(__name__)

    mongo_uri = os.getenv("MONGO_URI")
    database_name = os.getenv("DB_NAME")

    client = MongoClient(
        mongo_uri,
        serverSelectionTimeoutMS=5000
    )

    db = client[database_name]

    client.admin.command("ping")

    app.extensions["mongo_client"] = client
    app.extensions["mongo_db"] = db

    # Register Notes API
    app.register_blueprint(
        notes_bp,
        url_prefix="/api/notes"
    )

    @app.route("/")
    def home():
        return {
            "message": "Notes REST API is running!",
            "database": database_name,
            "status": "Connected"
        }

    return app