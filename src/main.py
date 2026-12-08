import sqlite3

from src.database import (
    init_db,
    add_room,
    get_all_rooms,
    delete_room,
    add_item,
    delete_item,
    get_all_items,
    get_shopping_list,
    change_item_bought,
    get_all_todos,
    add_todo,
    delete_todo,
    change_todo_done,
)


def print_menu():
    print("\n=== MOVING APP - MENU ===")
    print("[1] Show all rooms")
    print("[2] Add new room")
    print("[3] Delete room")
    print("[4] Show all items")
    print("[5] Add new item")
    print("[6] Delete item")
    print("[7] Change item bought status")
    print("[8] Show Shopping List")
    print("[9] Show all todos")
    print("[10] Add new todo")
    print("[11] Delete todo")
    print("[12] Change todo done status")
    print("[0] Exit")


def main():
    init_db()

    while True:
        print_menu()
        operation = input("\nWhat do you want to do? [0-12]: ").strip()

        if operation == "1":
            rooms = get_all_rooms()
            if not rooms:
                print("\nNo rooms found.")
            else:
                print("\nCurrent rooms in the apartment:")
                for room in rooms:
                    qm_display = f"{room['qm']} qm" if room["qm"] is not None else "N/A"
                    print(f"ID: {room['id']} | room: {room['name']} | size: {qm_display}")

        elif operation == "2":
            name = input("Room name: ").strip()
            if name == "":
                print("Room name cannot be empty.")
                continue

            qm_input = input("Size in qm (leave empty to skip): ").strip()
            if qm_input == "":
                qm = None
            else:
                try:
                    qm = int(qm_input)
                except ValueError:
                    print("Invalid number. Room was not saved.")
                    continue

            add_room(name, qm)
            print(f"Room '{name}' was saved!")

        elif operation == "3":
            try:
                room_id = int(input("Enter Room ID to delete: "))
                was_deleted = delete_room(room_id)
                if was_deleted:
                    print(f"Room ID {room_id} deleted.")
                else:
                    print(f"No room with ID {room_id} found.")
            except ValueError:
                print("Please enter a valid number for the ID.")
            except sqlite3.IntegrityError:
                print(
                    f"Blocked: Cannot delete Room ID {room_id} because items or todos are still assigned to it!"
                )

        elif operation == "4":
            items = get_all_items()
            if not items:
                print("\nNo items found.")
            else:
                print("\nCurrent item list:")
                for item in items:
                    status = "Bought" if item["is_bought"] == 1 else "Open"
                    price_display = f"{item['price']:.2f} €" if item["price"] is not None else "0.00 €"
                    print(
                        f"ID: {item['id']} | name: {item['name']} | type: {item['type']} | "
                        f"price: {price_display} | status: {status} | room: {item['room_name']}"
                    )

        elif operation == "5":
            rooms = get_all_rooms()
            if not rooms:
                print("\nNo rooms available! Please add a room first (Option 2).")
                continue

            print("\nAvailable rooms:")
            for room in rooms:
                print(f"  ID {room['id']}: {room['name']}")

            try:
                room_id = int(input("Enter Room ID for this item: "))
            except ValueError:
                print("Invalid Room ID. Item was not saved.")
                continue

            name = input("Item name: ").strip()
            if name == "":
                print("Item name cannot be empty.")
                continue

            item_type = input("Category/Type (e.g. Furniture, Decor, leave empty to skip): ").strip()
            if item_type == "":
                item_type = None

            price_input = input("Estimated price in € (leave empty to skip): ").strip()
            if price_input == "":
                price = None
            else:
                try:
                    price = float(price_input)
                except ValueError:
                    print("Invalid price. Item was not saved.")
                    continue

            bought_input = input("Already bought? (0 = No, 1 = Yes): ").strip()
            if bought_input not in ("0", "1"):
                print("Invalid input. Please enter 0 or 1. Item was not saved.")
                continue
            is_bought = int(bought_input)

            try:
                add_item(name, item_type, price, is_bought, room_id)
                print(f"Item '{name}' was added!")
            except sqlite3.IntegrityError:
                print(f"Error: Room ID {room_id} does not exist! Item was not saved.")

        elif operation == "6":
            try:
                item_id = int(input("Enter Item ID to delete: "))
                was_deleted = delete_item(item_id)
                if was_deleted:
                    print(f"Item {item_id} deleted.")
                else:
                    print(f"No item with ID {item_id} found.")
            except ValueError:
                print("Please enter a valid number for the ID.")

        elif operation == "7":
            try:
                item_id = int(input("Enter Item ID to change bought status: "))
                was_updated = change_item_bought(item_id)
                if was_updated:
                    print(f"Item {item_id} status was changed!")
                else:
                    print(f"No item with ID {item_id} found.")
            except ValueError:
                print("Please enter a valid number for the ID.")

        elif operation == "8":
            shopping_list = get_shopping_list()
            if not shopping_list:
                print("\nShopping list is empty!")
            else:
                print("\nCurrent shopping list:")
                for item in shopping_list:
                    status = "Bought" if item["is_bought"] == 1 else "Open"
                    price_display = f"{item['price']:.2f} €" if item["price"] is not None else "0.00 €"
                    print(
                        f"ID: {item['id']} | name: {item['name']} | type: {item['type']} | "
                        f"price: {price_display} | status: {status} | room: {item['room_name']}"
                    )

        elif operation == "9":
            todos = get_all_todos()
            if not todos:
                print("\nNo todos found.")
            else:
                print("\nCurrent todo list:")
                for todo in todos:
                    status = "Done" if todo["is_done"] == 1 else "Open"
                    room_display = todo["room_name"] if todo["room_name"] is not None else "General"
                    print(
                        f"ID: {todo['id']} | task: {todo['task']} | status: {status} | room: {room_display}"
                    )

        elif operation == "10":
            task = input("Todo task: ").strip()
            if task == "":
                print("Todo task cannot be empty.")
                continue

            rooms = get_all_rooms()
            if rooms:
                print("\nAvailable rooms:")
                for room in rooms:
                    print(f"  ID {room['id']}: {room['name']}")

            room_input = input("Enter Room ID for this todo (leave empty for General): ").strip()
            if room_input == "":
                room_id = None
            else:
                try:
                    room_id = int(room_input)
                except ValueError:
                    print("Invalid Room ID. Todo was not saved.")
                    continue

            done_input = input("Already done? (0 = No, 1 = Yes): ").strip()
            if done_input not in ("0", "1"):
                print("Invalid input. Please enter 0 or 1. Todo was not saved.")
                continue
            is_done = int(done_input)

            try:
                add_todo(task, is_done, room_id)
                print(f"Todo '{task}' was added!")
            except sqlite3.IntegrityError:
                print(f"Error: Room ID {room_id} does not exist! Todo was not saved.")

        elif operation == "11":
            try:
                todo_id = int(input("Enter Todo ID to delete: "))
                was_deleted = delete_todo(todo_id)
                if was_deleted:
                    print(f"Todo {todo_id} deleted.")
                else:
                    print(f"No todo with ID {todo_id} found.")
            except ValueError:
                print("Please enter a valid number for the ID.")

        elif operation == "12":
            try:
                todo_id = int(input("Enter Todo ID to change done status: "))
                was_updated = change_todo_done(todo_id)
                if was_updated:
                    print(f"Todo {todo_id} status was changed!")
                else:
                    print(f"No todo with ID {todo_id} found.")
            except ValueError:
                print("Please enter a valid number for the ID.")

        elif operation == "0":
            print("Goodbye! Good luck with your move.")
            break

        else:
            print("Invalid choice. Please enter a number between 0 and 12.")


if __name__ == "__main__":
    main()