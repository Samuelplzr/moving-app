from fastapi import FastAPI
from pydantic import BaseModel
from enum import StrEnum
from src.database import (
    init_db,
    get_all_rooms, add_room, delete_room,
    get_all_items, get_shopping_list, add_item, delete_item, change_item_bought,
    get_all_todos, add_todo, delete_todo, change_todo_done,
)

app = FastAPI(title = "moving-app API")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

class RoomCreate(BaseModel):
    name: str
    qm: int | None = None

class ItemType(StrEnum):
    Möbel = "Möbel"
    Elektrogerät = "Elektrogerät"
    Dekoration = "Dekoration"
    Werkzeug = "Werkzeug"

class ItemCreate(BaseModel):
    name: str
    type: ItemType | None = None
    price: float | None = None
    is_bought: bool = 0
    room_id: int | None = None

class TodoCreate(BaseModel):
    task: str
    is_done: bool = 0
    room_id: int | None = None

#ROOM-FUNCTIONS
@app.get("/rooms")
def read_rooms():
    rooms = get_all_rooms()
    return {"rooms" : rooms}

@app.post("/rooms")
def create_room(room: RoomCreate):
    add_room(room.name, room.qm)
    return {"message": f"Raum '{room.name}' wurde gespeichert!"}

@app.delete("/rooms/{room_id}")
def remove_room(room_id: int):
    delete_room(room_id)
    return {"message": f"Raum mit der ID '{room_id}' wurde gelöscht!"}

#ITEM-FUNCTIONS

@app.get("/items")
def read_items():
    items = get_all_items()
    return {"items": items}

@app.get("/items/shopping-list")
def read_shopping_list():
    shopping_list = get_shopping_list()
    return {"shopping": shopping_list}

@app.post("/items")
def create_item(item: ItemCreate):
    if item.type:
        item_type_str = item.type.value
    else:
        item_type_str = None
    add_item(item.name, item_type_str, item.price, item.is_bought, item.room_id)
    return {"message": f"Item '{item.name}' wurde gespeichert!"}

@app.delete("/items/{item_id}")
def remove_item(item_id: int):
    delete_item(item_id)
    return {"message": f"Item mit der ID '{item_id}' wurde gelöscht!"}

@app.put("/items/{item_id}")
def update_item_bought_status(item_id: int):
    change_item_bought(item_id)
    return{"message": f"Der gekauft-Status vom Item mit der ID'{item_id}' wurde geändert!"}

#TODO-FUNCTIONS
@app.get("/todos")
def read_todos():
    todos = get_all_todos()
    return {"todos": todos}

@app.post("/todos")
def create_todo(todo: TodoCreate):
    add_todo(todo.task, todo.is_done, todo.room_id)
    return {"message": f"Todo '{todo.task}' wurde gespeichert!"}

@app.delete("/todos/{todo_id}")
def remove_todo(todo_id: int):
    delete_todo(todo_id)
    return {"message": f"Todo mit der ID '{todo_id}' wurde gelöscht!"}

@app.put("/todos/{todo_id}")
def update_todo_done_status(todo_id: int):
    change_todo_done(todo_id)
    return{"message": f"Der erledigt-Status von todo'{todo_id}' wurde geändert!"}

