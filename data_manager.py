"""Datenbankzugriffe der MoviWeb App."""

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from models import Movie, User, db


class DataManager:
    """Liest und ändert Nutzer und Filme in der Datenbank."""

    def create_user(self, name):
        """Legt einen neuen Nutzer an und gibt ihn zurück."""
        user = User(name=name)
        db.session.add(user)
        self._commit()
        return user

    def get_users(self):
        """Gibt alle Nutzer, nach Namen sortiert, zurück."""
        return db.session.scalars(select(User).order_by(User.name)).all()
    def get_user(self, user_id):
        """Gibt den Nutzer zurück oder None."""
        return db.session.get(User, user_id)

    def get_movie(self, movie_id):
        """Gibt den Film zurück oder None."""
        return db.session.get(Movie, movie_id)
    
    def get_movies(self, user_id):
        """Gibt alle Filme eines Nutzers zurück."""
        query = (
            select(Movie)
            .where(Movie.user_id == user_id)
            .order_by(Movie.name)
        )
        return db.session.scalars(query).all()

    def add_movie(self, movie):
        """Speichert ein Movie-Objekt und gibt es zurück."""
        db.session.add(movie)
        self._commit()
        return movie

    def update_movie(self, movie_id, new_title):
        """Ändert den Titel. Gibt False zurück, wenn der Film fehlt."""
        movie = db.session.get(Movie, movie_id)
        if movie is None:
            return False
        movie.name = new_title
        self._commit()
        return True

    def delete_movie(self, movie_id):
        """Löscht einen Film. Gibt False zurück, wenn er fehlt."""
        movie = db.session.get(Movie, movie_id)
        if movie is None:
            return False
        db.session.delete(movie)
        self._commit()
        return True

    def _commit(self):
        """Speichert Änderungen und macht sie bei Fehlern rückgängig."""
        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            raise