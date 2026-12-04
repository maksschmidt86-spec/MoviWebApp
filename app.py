"""MoviWeb: eine Webanwendung für persönliche Filmlisten."""

import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy.exc import SQLAlchemyError

from data_manager import DataManager
from models import NAME_LENGTH, db

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATABASE_PATH = os.path.join(DATA_DIR, "movies.db")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATABASE_PATH}"
db.init_app(app)

data_manager = DataManager()


@app.route("/")
def index():
    """Zeigt alle Nutzer und das Formular für neue Nutzer."""
    users = data_manager.get_users()
    return render_template("index.html", users=users)


@app.route("/users", methods=["POST"])
def create_user():
    """Legt einen Nutzer an und leitet zur Startseite zurück."""
    name = request.form.get("name", "").strip()
    if not name or len(name) > NAME_LENGTH:
        flash(f"Bitte einen Namen mit 1 bis {NAME_LENGTH} Zeichen eingeben.")
        return redirect(url_for("index"))

    try:
        data_manager.create_user(name)
    except SQLAlchemyError:
        app.logger.exception("Nutzer konnte nicht gespeichert werden")
        flash("Der Nutzer konnte nicht gespeichert werden.")
    else:
        flash(f"Nutzer '{name}' wurde angelegt.")
    return redirect(url_for("index"))


@app.route("/users/<int:user_id>/movies")
def list_movies(user_id):
    """Platzhalter, bis die Filmliste gebaut ist."""
    return f"Filme von Nutzer {user_id} folgen bald."


os.makedirs(DATA_DIR, exist_ok=True)
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run()
