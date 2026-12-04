"""MoviWeb: eine Webanwendung für persönliche Filmlisten."""

import os

from flask import Flask
from markupsafe import escape

from data_manager import DataManager
from models import db

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATABASE_PATH = os.path.join(DATA_DIR, "movies.db")

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATABASE_PATH}"
db.init_app(app)

data_manager = DataManager()


@app.route("/")
def home():
    """Zeigt eine Begrüßung als Testseite."""
    return "Welcome to MoviWeb App!"


@app.route("/users")
def list_users():
    """Listet alle Nutzer vorübergehend als Text auf."""
    users = data_manager.get_users()
    return str(escape(users))


os.makedirs(DATA_DIR, exist_ok=True)
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run()