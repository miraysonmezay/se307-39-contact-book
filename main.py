from src.storage import load_contacts, save_contacts

def show_menu():
    print()
    print("=== Contact Book ===")
    print("1. Add contact")
    print("2. List contacts")
    print("3. Search")
    print("4. Edit contact")
    print("5. Delete contact")
    print("6. Export")
    print("0. Exit")

def main():
    contacts = load_contacts()
    print(f"{len(contacts)} contact(s) loaded.")

    while True:
        show_menu()
        choice = input("Your choice: ").strip()

        if choice == "0":
            save_contacts(contacts)
            print("Contacts saved. Goodbye!")
            break
        elif choice in ("1", "2", "3", "4", "5", "6"):
            print("This feature is not ready yet.")
        else:
            print("Invalid choice, please enter a number from the menu.")


if __name__ == "__main__":
    main()
