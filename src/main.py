from database import init_db, add_room, get_all_rooms, delete_room

def main():
    print("--- start moving-app ---")

    init_db()
    print("Database loaded successfully")

    raume = get_all_rooms()
    print("\ncurrent rooms in the new appartment:")
    for raum in raume:
        print(f"ID: {raum[0]} | Raum: {raum[1]} | Größe: {raum[2]}")

if __name__ == "__main__":
    main()