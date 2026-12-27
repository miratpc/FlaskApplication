import os

from flask import Flask
from pymongo import MongoClient

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only-secret")

client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
collection = client["bookstore_db"]["books"]

# Imported last because routes.py needs `app` and `collection`
import routes  # noqa: E402,F401
