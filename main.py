from src.storage import load_contacts, save_contacts
from src.validation import is_valid_email, is_valid_phone
from src.contacts import add_contact, search_contacts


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


def split_by_comma(text):
    """Turn 'a, b,c' into ['a', 'b', 'c'] and skip empty parts."""
    items = []
    for part in text.split(","):
        part = part.strip()
        if part != "":
            items.append(part)
    return items


def ask_name():
    name = input("Name: ").strip()
    while name == "":
        print("Name cannot be empty.")
        name = input("Name: ").strip()
    return name


def ask_phones():
    while True:
        phones = split_by_comma(input("Phone number(s), separated by commas: "))
        if len(phones) == 0:
            print("Please enter at least one phone number.")
            continue
        invalid = []
        for phone in phones:
            if not is_valid_phone(phone):
                invalid.append(phone)
        if len(invalid) == 0:
            return phones
        print("Invalid phone number(s): " + ", ".join(invalid))


def ask_email():
    email = input("E-mail: ").strip() 
    while not is_valid_email(email):
        print("Invalid e-mail address. Example: name@panem.test")
        email = input("E-mail: ").strip()
    return email


def add_contact_menu(contacts):
    print()
    print("--- Add contact ---")
    name = ask_name()
    phones = ask_phones()
    email = ask_email()
    groups = split_by_comma(input("Group(s), separated by commas (optional): "))
    contact_id = add_contact(contacts, name, phones, email, groups)
    save_contacts(contacts)
    print(f"Contact '{name}' added with ID {contact_id}.") 


def print_contact(contact_id, contact):
    print(f"[{contact_id}] {contact['name']}")
    print(f"    Phones:     {', '.join(contact['phones'])}")
    print(f"    E-mail:     {contact['email']}")
    if len(contact["groups"]) > 0:
        print(f"    Groups: {', '.join(contact['groups'])}")
    if contact["birthday"] != "":
        print(f"    Birthday: {contact['birthday']}")


def list_contacts_menu(contacts):
    print()
    print("--- All contacts ---")
    if len(contacts) == 0:
        print("No contacts yet.")
        return
    for contact_id, contact in contacts.items():
        print_contact(contact_id, contact)


def search_menu(contacts):
    print()
    print("--- Search ---")
    print("Where do you want to search?")
    print("1. All fields")
    print("2. Name")
    print("3. Phone")
    print("4. E-mail")
    print("5. Group")
    fields = {"1": "all", "2": "name", "3": "phone", "4": "email", "5": "group"}
    field_choice = input("Your choice (press Enter for all fields): ").strip()
    if field_choice == "":
        field_choice = "1"
    if field_choice not in fields:
        print("Invalid choice.")
        return


    query = input("Search for: ").strip()
    if query == "":
        print("Search text cannot be empty.")
        return


    results = search_contacts(contacts, query, fields[field_choice])
    if len(results) == 0:
        print(f"No contacts found for '{query}'.")
        return
    print(f"{len(results)} contact(s) found:")
    for contact_id, contact in results.items():
        print_contact(contact_id, contact)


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
        elif choice == "1":
            add_contact_menu(contacts)
        elif choice == "2":
            list_contacts_menu(contacts)
        elif choice == "3":
            search_menu(contacts)
        elif choice in ("4", "5", "6"):
            print("This feature is not ready yet.")
        else:
            print("Invalid choice, please enter a number from the menu.")


if __name__ == "__main__":
    main()
