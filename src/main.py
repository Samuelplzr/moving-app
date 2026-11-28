from database import init_db, add_room, get_all_rooms, delete_room, add_item, delete_item, get_all_items

def main():
    print("--- start moving-app ---")

    init_db()
    print("Database loaded successfully")

    #edit rooms
    
    add_room("Flur", None)
    add_room("WC", None)
    add_room("Wohnzimmer", None)
    add_room("Schlafzimmer", None)
    add_room("Küche", None)
    add_room("Badezimmer", None)
    add_room("Arbeitszimmer", None)

    #edit items 

    add_item("Kleiderstange", "Möbel", None, 1, 1)




    raume = get_all_rooms()
    print("\ncurrent rooms in the new appartment:")
    for raum in raume:
        print(f"ID: {raum[0]} | Raum: {raum[1]} | Größe: {raum[2]}")

    gegenstaende = get_all_items()
    print("\ncurrent item-list:")
    for gegenstand in gegenstaende:
        print(f"ID: {gegenstand[0]} | Name: {gegenstand[1]} | Typ: {gegenstand[2]} | Preis: {gegenstand[3]} | Wurde_gekauft: {gegenstand[4]} | Raum: {gegenstand[5]}")




if __name__ == "__main__":
    main()