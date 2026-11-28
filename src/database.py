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
            CREATE TABLE IF NOT EXISTS items(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                type TEXT,
                price REAL,
                is_bought INTEGER DEFAULT 0,
                room_id INTEGER,
                FOREIGN KEY (room_id) REFERENCES rooms (id)
            );
        """)

def add_room(name: str, floor: str):
    """adds a new room to the DB"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO rooms (name, qm) VALUES (?, ?)",
            (name, floor)
        )

def delete_room(room_id: int):
    """Deletes a room from the DB by its id."""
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
        cursor.execute("SELECT id, name, qm FROM rooms")
        return cursor.fetchall()

    

def add_item(name: str, type: str, price: float, is_bought: int, room_id: int):
    """adds a new item to the DB"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO items (name, type, price, is_bought, room_id) VALUES (?, ?, ?, ?, ?)",
            (name, type, price, is_bought, room_id)
        )

def delete_item(item_id : int):
    """Deletes a item from the DB by its id."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM items WHERE id = ?",
            (item_id,)
        )

def get_all_items():
    """reads every item in DB"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""SELECT items.id, items.name, items.type, items.price, items.is_bought, rooms.name 
        FROM items
        INNER JOIN rooms ON items.room_id = rooms.id""")
        return cursor.fetchall()