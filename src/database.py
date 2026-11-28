import sqlite3
from pathlib import Path

DB_Path = Path("data/move.db")

def get_connection():
    """Creates Connection to SQLite-DB"""

    DB_Path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_Path)
    conn.execute("PRAGMA foreign_keys = ON")

    return conn 

def init_db():
    """Creates the table, if not already created"""

    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rooms(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                qm INTEGER
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS boxes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                box_number TEXT NOT NULL UNIQUE,
                room_id INTEGER,
                is_fragile INTEGER DEFAULT 0,
                status TEXT DEFAULT 'filled',
                FOREIGN KEY (room_id) REFERENCES rooms (id)
            );
        """)

def add_room(name: str, floor: str):
    """adds a new room to the DB"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO rooms (name, floor) VALUES (?, ?)",
            (name, floor)
        )

def delete_room(room_id: int):
    """Deletes a room from the DB by its ID."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM rooms WHERE id = ?",
            (room_id,)
        )

def get_all_rooms():
    """reads every safed room in DB"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, floor FROM rooms")
        return cursor.fetchall()