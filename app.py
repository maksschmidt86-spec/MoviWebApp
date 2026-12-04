"""MoviWeb: eine Webanwendung für persönliche Filmlisten."""

import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy.exc import SQLAlchemyError

from data_manager import DataManager
from models import NAME_LENGTH, TITLE_LENGTH, Movie, db
from omdb import OMDbError, fetch_movie

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))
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
    """Zeigt die Filme eines Nutzers."""
    user = data_manager.get_user(user_id)
    if user is None:
        flash("Dieser Nutzer wurde nicht gefunden.")
        return redirect(url_for("index"))
    movies = data_manager.get_movies(user_id)
    return render_template("movies.html", user=user, movies=movies)


@app.route("/users/<int:user_id>/movies", methods=["POST"])
def add_movie(user_id):
    """Holt die Filmdaten von OMDb und speichert den Film."""
    if data_manager.get_user(user_id) is None:
        flash("Dieser Nutzer wurde nicht gefunden.")
        return redirect(url_for("index"))

    back = redirect(url_for("list_movies", user_id=user_id))
    title = request.form.get("title", "").strip()
    if not title:
        flash("Bitte einen Filmtitel eingeben.")
        return back

    try:
        details = fetch_movie(title)
        if details is None:
            flash(f"Kein Film mit dem Titel '{title}' gefunden.")
            return back
        details["name"] = details["name"][:TITLE_LENGTH]
        data_manager.add_movie(Movie(user_id=user_id, **details))
    except OMDbError as error:
        flash(str(error))
    except SQLAlchemyError:
        app.logger.exception("Film konnte nicht gespeichert werden")
        flash("Der Film konnte nicht gespeichert werden.")
    else:
        flash(f"'{details['name']}' wurde hinzugefügt.")
    return back


def find_user_movie(user_id, movie_id):
    """Gibt den Film nur zurück, wenn er diesem Nutzer gehört."""
    movie = data_manager.get_movie(movie_id)
    if movie is None or movie.user_id != user_id:
        return None
    return movie


@app.route(
    "/users/<int:user_id>/movies/<int:movie_id>/update", methods=["POST"]
)
def update_movie(user_id, movie_id):
    """Ändert den Titel eines Films."""
    back = redirect(url_for("list_movies", user_id=user_id))
    title = request.form.get("title", "").strip()
    if find_user_movie(user_id, movie_id) is None:
        flash("Dieser Film wurde nicht gefunden.")
    elif not title or len(title) > TITLE_LENGTH:
        flash(f"Der Titel braucht 1 bis {TITLE_LENGTH} Zeichen.")
    else:
        try:
            data_manager.update_movie(movie_id, title)
        except SQLAlchemyError:
            app.logger.exception("Titel konnte nicht geändert werden")
            flash("Der Titel konnte nicht geändert werden.")
        else:
            flash("Der Titel wurde geändert.")
    return back


@app.route(
    "/users/<int:user_id>/movies/<int:movie_id>/delete", methods=["POST"]
)
def delete_movie(user_id, movie_id):
    """Löscht einen Film aus der Liste des Nutzers."""
    back = redirect(url_for("list_movies", user_id=user_id))
    if find_user_movie(user_id, movie_id) is None:
        flash("Dieser Film wurde nicht gefunden.")
        return back
    try:
        data_manager.delete_movie(movie_id)
    except SQLAlchemyError:
        app.logger.exception("Film konnte nicht gelöscht werden")
        flash("Der Film konnte nicht gelöscht werden.")
    else:
        flash("Der Film wurde gelöscht.")
    return back


@app.errorhandler(404)
def page_not_found(error):
    """Zeigt eine eigene Seite für unbekannte Adressen."""
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_error(error):
    """Setzt die Datenbanksitzung zurück und zeigt eine Fehlerseite."""
    db.session.rollback()
    return render_template("500.html"), 500


os.makedirs(DATA_DIR, exist_ok=True)
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run()
