import sqlite3
from pathlib import Path

DB_Path = Path("data/move.db")

def get_connection():
    DB_Path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_Path)
    conn.execute("PRAGMA foreign_keys = ON")

    return conn 

def init_db():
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

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS todos(
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            task TEXT NOT NULL,
            is_done INTEGER DEFAULT 0,
            room_id INTEGER,
            FOREIGN KEY (room_id) REFERENCES rooms (id)
            )
        """)

def add_room(name: str, floor: str):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO rooms (name, qm) VALUES (?, ?)",
            (name, floor)
        )

def delete_room(room_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM rooms WHERE id = ?",
            (room_id,)
        )

def get_all_rooms():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, qm FROM rooms")
        return cursor.fetchall()

    

def add_item(name: str, type: str, price: float, is_bought: int = 0, room_id: int = None):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO items (name, type, price, is_bought, room_id) VALUES (?, ?, ?, ?, ?)",
            (name, type, price, is_bought, room_id)
        )

def delete_item(item_id : int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM items WHERE id = ?",
            (item_id,)
        )

def update_is_bought(item_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """UPDATE items
            SET is_bought = 1
            WHERE id = ?""",
            (item_id,)
        )

def get_all_items():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""SELECT items.id, items.name, items.type, items.price, items.is_bought, rooms.name 
        FROM items
        INNER JOIN rooms ON items.room_id = rooms.id""")
        return cursor.fetchall()

def show_shopping_list():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""SELECT items.id, items.name, items.type, items.price, items.is_bought, rooms.name 
        FROM items
        INNER JOIN rooms ON items.room_id = rooms.id
        WHERE is_bought = 0""")
        return cursor.fetchall()

def add_todo(task: str, is_done: int = 0, room_id: int = None):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO todos (task, is_done, room_id) VALUES (?, ?, ?)",
                    (task, is_done, room_id)
                    )

def delete_todo(todo_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM todos WHERE id = ?",
            (todo_id,)
        )

def update_is_done(todo_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """UPDATE todos
            SET is_done = 1
            WHERE id = ?""",
            (todo_id,)
        )

def get_all_todos():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""SELECT todos.id, todos.task, todos.is_done, rooms.name
    FROM todos
    LEFT JOIN rooms ON todos.room_id = rooms.id
    """)
    return cursor.fetchall()
    