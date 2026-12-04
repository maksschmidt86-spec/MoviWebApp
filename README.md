# MoviWeb App

Eine Flask-Webanwendung, in der Nutzer ihre Lieblingsfilme verwalten.
Die Filmdaten kommen von der OMDb-API.

**Live-Demo:** https://maksymilianschmidt86.pythonanywhere.com

## Funktionen

- Nutzer anlegen und auswählen
- Filme über den Titel hinzufügen (Poster, Jahr und Regie von OMDb)
- Filmtitel ändern und Filme löschen
- Eigene Fehlerseiten für 404 und 500

## Technik

Python, Flask, Flask-SQLAlchemy, SQLite, Jinja2, CSS

## Installation

1. Repository klonen und in den Ordner wechseln
2. `python3 -m venv .venv`
3. `source .venv/bin/activate`
4. `pip install -r requirements.txt`
5. Datei `.env` anlegen mit `OMDB_API_KEY=dein_schluessel`
   und `SECRET_KEY=eine_lange_zufaellige_zeichenkette`
6. `python app.py` und http://127.0.0.1:5000 öffnen