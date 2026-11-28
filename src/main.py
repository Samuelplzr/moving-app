from database import init_db, add_room, get_all_rooms

def main():
    print("--- start moving-app ---")

    init_db()
    print("Database loaded successfully")

    add_room("Kitchen", "EG")
    add_room("WC", "1. OG")

    raume = get_all_rooms()
    print("\ncurrent rooms in the new appartment:")
    for raum in raume:
        print(f"ID: {raum[0]} | Raum: {raum[1]} | Etage: {raum[2]}")

if __name__ == "__main__":
    main()