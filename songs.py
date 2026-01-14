# Song-Dictionary-Funktionen und Playlist-Datenbank für das hitplayer-Spiel

import json
import sqlite3
import random
from pathlib import Path

# Pfade
DB_PATH = Path(__file__).parent / "playlists.db"
SONGS_JSON_PATH = Path(__file__).parent / "songs.json"


# === SONG-FUNKTIONEN (Dictionary-basiert) ===

def create_song(title: str, artist: str, year: int, genre: str) -> dict:
    """Erstellt ein Song-Dictionary.
    
    Parameter:
        title: Titel des Songs
        artist: Künstler/Band
        year: Erscheinungsjahr
        genre: Musikgenre (z.B. "Rock", "Pop", "Hip-Hop")
    
    Returns:
        Dictionary mit den Keys 'title', 'artist', 'year', 'genre'
    
    Beispiel:
        song = create_song("Bohemian Rhapsody", "Queen", 1975, "Rock")
        # Ergebnis: {'title': 'Bohemian Rhapsody', 'artist': 'Queen', 'year': 1975, 'genre': 'Rock'}
    """
    # TODO: Dictionary mit den Keys 'title', 'artist', 'year', 'genre' zurückgeben
    pass


def get_search_query(song: dict) -> str:
    """Gibt den Suchbegriff für Deezer zurück (Um das passende Lied für die Tonausgabe zu finden).
    
    Parameter:
        song: Song-Dictionary
    
    Returns:
        Text im Format "{artist} {title}"
    
    Beispiel:
        song = {'title': 'Bohemian Rhapsody', 'artist': 'Queen', 'year': 1975, 'genre': 'Rock'}
        query = get_search_query(song)
        # Ergebnis: "Queen Bohemian Rhapsody"
    """
    # TODO: Format: "{artist} {title}" aus dem Dictionary
    pass


def song_to_string(song: dict) -> str:
    """Formatiert einen Song als String für die Ergebnisausgabe.
    
    Parameter:
        song: Song-Dictionary
    
    Returns:
        Formatierter String im Format "{title} - {artist} ({year})"
    
    Beispiel:
        song = {'title': 'Bohemian Rhapsody', 'artist': 'Queen', 'year': 1975, 'genre': 'Rock'}
        text = song_to_string(song)
        # Ergebnis: "Bohemian Rhapsody - Queen (1975)"
    """
    # TODO: Format: "{title} - {artist} ({year})"
    # Hinweis: Verwende f-String oder .format()
    pass


def load_songs_from_json(filepath: Path = SONGS_JSON_PATH) -> list[dict]:
    """Lädt Songs aus einer JSON-Datei.
    
    Args:
        filepath: Pfad zur JSON-Datei (Standard: songs.json im gleichen Verzeichnis)
    
    Returns:
        Liste von Song-Dictionaries
    
    Beispiel:
        songs = load_songs_from_json()
        # Ergebnis: [{'title': '...', 'artist': '...', ...}, ...]
    """
    # TODO: JSON-Datei öffnen und laden
    # Hinweis 1: with open(filepath, 'r', encoding='utf-8') as f:
    # Hinweis 2: json.load(f) gibt die Liste zurück
    # TODO: Liste von Song-Dictionaries zurückgeben
    pass


# === PLAYLIST-DATENBANK-FUNKTIONEN (SQLite) ===

def init_database(db_path: Path = DB_PATH):
    """Initialisiert die Datenbank mit den benötigten Tabellen.
    
    Erstellt zwei Tabellen:
    - playlists: Speichert Playlist-Namen
    - playlist_songs: Speichert Songs in Playlists
    
    Args:
        db_path: Pfad zur Datenbankdatei
    """
    # TODO: Verbindung zur Datenbank herstellen
    # Hinweis: conn = sqlite3.connect(db_path)
    # Hinweis: cursor = conn.cursor()
    
    # TODO: Tabelle 'playlists' erstellen (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)
    # Hinweis: cursor.execute("CREATE TABLE IF NOT EXISTS playlists (...)")
    
    # TODO: Tabelle 'playlist_songs' erstellen
    # Spalten: id INTEGER PRIMARY KEY AUTOINCREMENT, 
    #          playlist_id INTEGER, 
    #          title TEXT, 
    #          artist TEXT, 
    #          year INTEGER, 
    #          genre TEXT
    # TODO: Foreign Key Constraint für playlist_id
    # Hinweis: FOREIGN KEY (playlist_id) REFERENCES playlists(id)
    
    # TODO: Änderungen speichern und Verbindung schließen
    # Hinweis: conn.commit() und conn.close()
    pass


def create_playlist(name: str, db_path: Path = DB_PATH) -> int:
    """Erstellt eine neue Playlist in der Datenbank.
    
    Args:
        name: Name der Playlist
        db_path: Pfad zur Datenbankdatei
    
    Returns:
        ID der neu erstellten Playlist
    
    Beispiel:
        playlist_id = create_playlist("80s Hits")
        # Ergebnis: 1 (oder eine andere ID)
    """
    # TODO: Verbindung zur Datenbank herstellen
    # TODO: INSERT in playlists-Tabelle
    # Hinweis: cursor.execute("INSERT INTO playlists (name) VALUES (?)", (name,))
    # TODO: playlist_id zurückgeben (lastrowid)
    # Hinweis: playlist_id = cursor.lastrowid
    # TODO: Änderungen speichern und Verbindung schließen
    pass


def add_song_to_playlist(playlist_id: int, song: dict, db_path: Path = DB_PATH):
    """Fügt einen Song zu einer Playlist hinzu.
    
    Args:
        playlist_id: ID der Playlist
        song: Song-Dictionary mit 'title', 'artist', 'year', 'genre'
        db_path: Pfad zur Datenbankdatei
    
    Beispiel:
        song = create_song("Take On Me", "a-ha", 1985, "Pop")
        add_song_to_playlist(1, song)
    """
    # TODO: Verbindung zur Datenbank herstellen
    # TODO: INSERT in playlist_songs-Tabelle
    # Hinweis: cursor.execute("INSERT INTO playlist_songs (playlist_id, title, artist, year, genre) VALUES (?, ?, ?, ?, ?)", ...)
    # TODO: song-Dictionary auspacken und speichern
    # Hinweis: (playlist_id, song['title'], song['artist'], song['year'], song['genre'])
    # TODO: Änderungen speichern und Verbindung schließen
    pass


def get_playlist_songs(playlist_id: int, db_path: Path = DB_PATH) -> list[dict]:
    """Gibt alle Songs einer Playlist zurück.
    
    Args:
        playlist_id: ID der Playlist
        db_path: Pfad zur Datenbankdatei
    
    Returns:
        Liste von Song-Dictionaries
    
    Beispiel:
        songs = get_playlist_songs(1)
        # Ergebnis: [{'title': '...', 'artist': '...', 'year': ..., 'genre': '...'}, ...]
    """
    # TODO: Verbindung zur Datenbank herstellen
    # TODO: SELECT aus playlist_songs-Tabelle WHERE playlist_id = ?
    # Hinweis: cursor.execute("SELECT title, artist, year, genre FROM playlist_songs WHERE playlist_id = ?", (playlist_id,))
    # TODO: Alle Zeilen holen mit fetchall()
    # TODO: Liste von Song-Dictionaries zurückgeben
    # Hinweis: Für jede Zeile ein Dictionary erstellen mit create_song() oder manuell
    # TODO: Verbindung schließen
    pass


def get_random_song_from_playlist(playlist_id: int, db_path: Path = DB_PATH) -> dict:
    """Gibt einen zufälligen Song aus der Playlist zurück.
    
    Args:
        playlist_id: ID der Playlist
        db_path: Pfad zur Datenbankdatei
    
    Returns:
        Zufälliges Song-Dictionary
    
    Beispiel:
        song = get_random_song_from_playlist(1)
        # Ergebnis: {'title': 'Take On Me', 'artist': 'a-ha', ...}
    """
    # TODO: Alle Songs der Playlist laden
    # Hinweis: songs = get_playlist_songs(playlist_id, db_path)
    # TODO: random.choice() verwenden
    # Hinweis: return random.choice(songs)
    pass


def get_all_playlists(db_path: Path = DB_PATH) -> list[dict]:
    """Gibt alle Playlists zurück.
    
    Args:
        db_path: Pfad zur Datenbankdatei
    
    Returns:
        Liste von Dictionaries mit 'id' und 'name'
    
    Beispiel:
        playlists = get_all_playlists()
        # Ergebnis: [{'id': 1, 'name': '80s Hits'}, {'id': 2, 'name': 'Rock Classics'}]
    """
    # TODO: Verbindung zur Datenbank herstellen
    # TODO: SELECT id, name FROM playlists
    # TODO: Liste von Dictionaries mit 'id' und 'name' zurückgeben
    # Hinweis: [{'id': row[0], 'name': row[1]} for row in cursor.fetchall()]
    # TODO: Verbindung schließen
    pass


def get_playlist_length(playlist_id: int, db_path: Path = DB_PATH) -> int:
    """Gibt die Anzahl der Songs in einer Playlist zurück.
    
    Args:
        playlist_id: ID der Playlist
        db_path: Pfad zur Datenbankdatei
    
    Returns:
        Anzahl der Songs
    
    Beispiel:
        count = get_playlist_length(1)
        # Ergebnis: 5
    """
    # TODO: Verbindung zur Datenbank herstellen
    # TODO: COUNT(*) aus playlist_songs-Tabelle WHERE playlist_id = ?
    # Hinweis: cursor.execute("SELECT COUNT(*) FROM playlist_songs WHERE playlist_id = ?", (playlist_id,))
    # Hinweis: return cursor.fetchone()[0]
    # TODO: Verbindung schließen
    pass


# === GLOBALE VARIABLEN ===

# Songs werden aus JSON geladen
SONGS = []  # Wird beim Programmstart mit load_songs_from_json() gefüllt

# Playlists (Liste von Playlist-IDs)
PLAYLISTS = []  # Wird mit Playlist-IDs gefüllt

# Datenbank initialisieren beim ersten Start
# init_database()

# Beispiel: Songs aus JSON laden
# SONGS = load_songs_from_json()
# print(f"{len(SONGS)} Songs geladen")

# Beispiel: Playlists erstellen
# playlist_80s_id = create_playlist("80s Hits")
# add_song_to_playlist(playlist_80s_id, create_song("Take On Me", "a-ha", 1985, "Pop"))
# add_song_to_playlist(playlist_80s_id, create_song("Sweet Dreams", "Eurythmics", 1983, "Pop"))
# add_song_to_playlist(playlist_80s_id, create_song("Billie Jean", "Michael Jackson", 1983, "Pop"))
# PLAYLISTS.append(playlist_80s_id)
# 
# playlist_rock_id = create_playlist("Rock Classics")
# add_song_to_playlist(playlist_rock_id, create_song("Bohemian Rhapsody", "Queen", 1975, "Rock"))
# add_song_to_playlist(playlist_rock_id, create_song("Stairway to Heaven", "Led Zeppelin", 1971, "Rock"))
# PLAYLISTS.append(playlist_rock_id)
#
# Beispiel: Playlists anzeigen
# playlists = get_all_playlists()
# for pl in playlists:
#     songs = get_playlist_songs(pl['id'])
#     print(f"{pl['name']}: {len(songs)} Songs")