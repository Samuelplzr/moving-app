from fastapi import FastAPI
from pydantic import BaseModel
from src.database import init_db, get_all_rooms, add_room

app = FastAPI()

init_db()

class RoomCreate(BaseModel):
    name: str
    qm: int | None = None

@app.get("/rooms")
def read_rooms():
    rooms = get_all_rooms()
    return {"rooms" : rooms}

@app.post("/rooms")
def create_room(room: RoomCreate):
    add_room(room.name, room.qm)
    return {"message": f"Raum '{room.name}' wurde gespeichert!"}