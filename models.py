"""Datenbankmodelle der MoviWeb App."""

from flask_sqlalchemy import SQLAlchemy

NAME_LENGTH = 100
TITLE_LENGTH = 200

db = SQLAlchemy()


class User(db.Model):
    """Ein Nutzer der App."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(NAME_LENGTH), nullable=False)

    def __repr__(self):
        """Gibt den Nutzer lesbar aus."""
        return f"User {self.id}: {self.name}"


class Movie(db.Model):
    """Ein Lieblingsfilm eines Nutzers."""

    __tablename__ = "movies"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(TITLE_LENGTH), nullable=False)
    director = db.Column(db.String(NAME_LENGTH), nullable=True)
    year = db.Column(db.Integer, nullable=True)
    poster_url = db.Column(db.String, nullable=True)
    user_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False
    )