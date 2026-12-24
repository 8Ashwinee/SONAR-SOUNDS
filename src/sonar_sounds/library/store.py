
import sqlite3
from pathlib import Path

from sonar_sounds.metadata.reader import read_metadata


class LibraryStore:
    """Manages SONAR SOUNDS local music library storage."""

    def __init__(self, db_path=None):
        if db_path is None:
            db_path = Path.home() / ".sonar_sounds" / "library.db"

        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self.create_tables()

    def connect(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def create_tables(self):
        with self.connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS tracks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    path TEXT NOT NULL UNIQUE,
                    title TEXT NOT NULL,
                    artist TEXT NOT NULL DEFAULT 'Unknown Artist',
                    album TEXT NOT NULL DEFAULT 'Unknown Album',
                    duration REAL NOT NULL DEFAULT 0,
                    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Upgrade older databases without deleting existing tracks.
            existing_columns = {
                row["name"]
                for row in connection.execute(
                    "PRAGMA table_info(tracks)"
                ).fetchall()
            }

            migrations = {
                "artist": (
                    "ALTER TABLE tracks ADD COLUMN "
                    "artist TEXT NOT NULL DEFAULT 'Unknown Artist'"
                ),
                "album": (
                    "ALTER TABLE tracks ADD COLUMN "
                    "album TEXT NOT NULL DEFAULT 'Unknown Album'"
                ),
                "duration": (
                    "ALTER TABLE tracks ADD COLUMN "
                    "duration REAL NOT NULL DEFAULT 0"
                ),
            }

            for column, sql in migrations.items():
                if column not in existing_columns:
                    connection.execute(sql)

    def add_track(self, path):
        path = Path(path).resolve()
        metadata = read_metadata(path)

        with self.connect() as connection:
            cursor = connection.execute(
                """
                INSERT OR IGNORE INTO tracks
                (path, title, artist, album, duration)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    str(path),
                    metadata["title"],
                    metadata["artist"],
                    metadata["album"],
                    metadata["duration"],
                )
            )

            return cursor.rowcount == 1

    def get_tracks(self):
        with self.connect() as connection:
            rows = connection.execute(
                """
                SELECT id, path, title, artist, album, duration, date_added
                FROM tracks
                ORDER BY title COLLATE NOCASE
                """
            ).fetchall()

        return [dict(row) for row in rows]

    def search_tracks(self, query):
        cleaned = (query or "").strip()
        if not cleaned:
            return self.get_tracks()

        escaped = (
            cleaned.replace("\\", "\\\\")
            .replace("%", "\\%")
            .replace("_", "\\_")
        )
        pattern = f"%{escaped}%"


    def search_tracks(self, query):
        """Search tracks by title, artist, or album."""
        query = query.strip()

        if not query:
            return self.get_tracks()

        search_query = f"%{query}%"

    
        with self.connect() as connection:
            rows = connection.execute(
                """
                SELECT id, path, title, artist, album, duration, date_added
                FROM tracks
                WHERE title LIKE ? ESCAPE '\\' COLLATE NOCASE
                   OR artist LIKE ? ESCAPE '\\' COLLATE NOCASE
                   OR album LIKE ? ESCAPE '\\' COLLATE NOCASE
                ORDER BY title COLLATE NOCASE
                """,
                (pattern, pattern, pattern),
                WHERE title LIKE ?
                   OR artist LIKE ?
                   OR album LIKE ?
                ORDER BY title COLLATE NOCASE
                """,
                (search_query, search_query, search_query)
            ).fetchall()

        return [dict(row) for row in rows]


    def remove_missing_tracks(self):
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT id, path FROM tracks"
            ).fetchall()

            missing = [
                (row["id"],)
                for row in rows
                if not Path(row["path"]).is_file()
            ]

            connection.executemany(
                "DELETE FROM tracks WHERE id = ?",
                missing
            )

        return len(missing)
