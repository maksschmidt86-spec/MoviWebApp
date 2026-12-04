"""Abfrage von Filmdaten bei der OMDb-API."""

import json
import os
import urllib.parse
import urllib.request

OMDB_URL = "https://www.omdbapi.com/"
TIMEOUT_SECONDS = 10
YEAR_DIGITS = 4


class OMDbError(Exception):
    """Die Abfrage bei OMDb ist fehlgeschlagen."""


def _clean(value):
    """Macht aus dem OMDb-Platzhalter 'N/A' den Wert None."""
    return None if value in (None, "N/A") else value


def fetch_movie(title):
    """Sucht einen Film. Gibt ein Dictionary oder None zurück."""
    api_key = os.environ.get("OMDB_API_KEY", "").strip()
    if not api_key:
        raise OMDbError("Es ist kein OMDB_API_KEY hinterlegt.")

    query = urllib.parse.urlencode({"apikey": api_key, "t": title})
    try:
        with urllib.request.urlopen(
            f"{OMDB_URL}?{query}", timeout=TIMEOUT_SECONDS
        ) as response:
            data = json.load(response)
    except (OSError, ValueError) as error:
        raise OMDbError(
            "OMDb ist nicht erreichbar oder der Schlüssel ist ungültig."
        ) from error

    if data.get("Response") != "True":
        return None

    year = (_clean(data.get("Year")) or "")[:YEAR_DIGITS]
    return {
        "name": data["Title"],
        "director": _clean(data.get("Director")),
        "year": int(year) if year.isdigit() else None,
        "poster_url": _clean(data.get("Poster")),
    }