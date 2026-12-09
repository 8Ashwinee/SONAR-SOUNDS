import sqlite3
from pathlib import Path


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
                    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def add_track(self, path):
        path = Path(path).resolve()

        with self.connect() as connection:
            cursor = connection.execute(
                """
                INSERT OR IGNORE INTO tracks (path, title)
                VALUES (?, ?)
                """,
                (str(path), path.stem)
            )

            return cursor.rowcount == 1

    def get_tracks(self):
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT id, path, title FROM tracks ORDER BY title COLLATE NOCASE"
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
