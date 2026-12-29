"""Contact Book with Search: the console menu. Run this file to start the program."""

import os

from src.storage import load_contacts, save_contacts
from src.validation import is_valid_email, is_valid_phone
from src.contacts import add_contact, search_contacts, update_contact, delete_contact
from src.export import export_to_csv, export_to_vcard


def show_menu():
    """Print the main menu."""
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


def ask_phones(current=None):
    """Ask for phone numbers. When editing, Enter keeps the current numbers."""
    prompt = "Phone number(s), separated by commas"
    if current is not None:
        prompt = prompt + f" [{', '.join(current)}]"
    prompt = prompt + ": "
    while True:
        phones = split_by_comma(input(prompt))
        if len(phones) == 0:
            if current is not None:
                return current
            print("Please enter at least one phone number.")
            continue
        invalid = []
        for phone in phones:
            if not is_valid_phone(phone):
                invalid.append(phone)
        if len(invalid) == 0:
            return phones
        print("Invalid phone number(s): " + ", ".join(invalid))


def ask_email(current=None):
    """Ask for e-mail address. When editing, Enter keeps the current one."""
    prompt = "E-mail: "
    if current is not None:
        prompt = f"E-mail [{current}]: "
    while True:
        email = input(prompt).strip()
        if email == "" and current is not None:
            return current
        if is_valid_email(email):
            return email
        print("Invalid e-mail address. Example: name@panem.test")


def add_contact_menu(contacts):
    """Ask for the details of a new contact, add it and save the file."""
    print()
    print("--- Add contact --- (leave the name empty to cancel)")
    name = input("Name: ").strip()
    if name == "":
        print("Cancelled. No contact was added.")
        return
    phones = ask_phones()
    email = ask_email()
    groups = split_by_comma(input("Group(s), separated by commas (optional): "))
    contact_id = add_contact(contacts, name, phones, email, groups)
    # Save right away, so the new contact is not lost if the program stops
    save_contacts(contacts)
    print(f"Contact '{name}' added with ID {contact_id}.")


def print_contact(contact_id, contact):
    """Print one contact in a readable format."""
    print(f"[{contact_id}] {contact['name']}")
    print(f"    Phones:     {', '.join(contact['phones'])}")
    print(f"    E-mail:     {contact['email']}")
    if len(contact["groups"]) > 0:
        print(f"    Groups: {', '.join(contact['groups'])}")
    if contact["birthday"] != "":
        print(f"    Birthday: {contact['birthday']}")


def list_contacts_menu(contacts):
    """Print every contact in the contact book."""
    print()
    print("--- All contacts ---")
    if len(contacts) == 0:
        print("No contacts yet.")
        return
    for contact_id, contact in contacts.items():
        print_contact(contact_id, contact)


def search_menu(contacts):
    """Ask where and what to search, then print the matching contacts."""
    print()
    print("--- Search ---")
    print("Where do you want to search?")
    print("1. All fields")
    print("2. Name")
    print("3. Phone")
    print("4. E-mail")
    print("5. Group")
    print("6. Birthday")
    # Turn the menu number into the field name that search_contacts expects
    fields = {"1": "all", "2": "name", "3": "phone", "4": "email", "5": "group", "6": "birthday"}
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


def edit_contact_menu(contacts):
    """Ask for a contact ID and let the user change its details."""
    print()
    print("--- Edit contact ---")
    contact_id = input("ID of the contact to edit (press Enter to cancel): ").strip()
    if contact_id == "":
        print("Cancelled.")
        return
    if contact_id not in contacts:
        print(f"There is no contact with ID {contact_id}.")
        return

    contact = contacts[contact_id]
    print_contact(contact_id, contact)
    print("Type a new value, or press Enter to keep the value in [brackets].")

    # For every value, pressing Enter keeps the current one
    name = input(f"Name [{contact['name']}]: ").strip()
    if name == "":
        name = contact["name"]
    phones = ask_phones(contact["phones"])
    email = ask_email(contact["email"])
    groups_text = input(f"Group(s) [{', '.join(contact['groups'])}]: ").strip()
    if groups_text == "":
        groups = contact["groups"]
    else:
        groups = split_by_comma(groups_text)

    if update_contact(contacts, contact_id, name, phones, email, groups):
        save_contacts(contacts)
        print(f"Contact {contact_id} updated.")
    else:
        print("The contact could not be updated.")


def delete_contact_menu(contacts):
    """Ask for a contact ID and delete that contact after a confirmation."""
    print()
    print("--- Delete contact ---")
    contact_id = input("ID of the contact to delete (press Enter to cancel): ").strip()
    if contact_id == "":
        print("Cancelled.")
        return
    if contact_id not in contacts:
        print(f"There is no contact with ID {contact_id}.")
        return

    # Remember the name now, because the contact will be gone after deleting
    name = contacts[contact_id]["name"]
    print_contact(contact_id, contacts[contact_id])
    answer = input("Are you sure you want to delete this contact? (y/n): ").strip().lower()
    if answer != "y" and answer != "yes":
        print("Cancelled. The contact was not deleted.")
        return

    if delete_contact(contacts, contact_id):
        save_contacts(contacts)
        print(f"Contact '{name}' deleted.")
    else:
        print("The contact could not be deleted.")


def export_menu(contacts):
    """Ask for a format and a file name, then export all contacts."""
    print()
    print("--- Export ---")
    if len(contacts) == 0:
        print("There are no contacts to export.")
        return
    print("1. CSV (for Excel)")
    print("2. vCard (for phones and e-mail programs)")
    file_format = input("Format (press Enter for CSV): ").strip()
    if file_format == "" or file_format == "1":
        extension = ".csv"
    elif file_format == "2":
        extension = ".vcf"
    else:
        print("Invalid choice.")
        return

    file_name = input(f"File name (press Enter for contacts{extension}): ").strip()
    if file_name == "":
        file_name = "contacts" + extension
    if not file_name.lower().endswith(extension):
        file_name = file_name + extension
    # Windows does not allow these characters in a file name
    for char in '\\/:*?"<>|':
        if char in file_name:
            print(f"The file name cannot contain {char}")
            return
    path = os.path.join("exports", file_name)

    # Windows does not let us write a file that is open in Excel
    try:
        if extension == ".csv":
            count = export_to_csv(contacts, path)
        else:
            count = export_to_vcard(contacts, path)
    except PermissionError:
        print(f"Could not write {path}. Is the file open in another program?")
        return
    print(f"{count} contact(s) exported to {path}")


def main():
    """Load the contacts and show the menu until the user chooses 0."""
    contacts = load_contacts()
    print(f"{len(contacts)} contact(s) loaded.")

    while True:
        show_menu()
        choice = input("Your choice: ").strip()

        if choice == "0":
            # Save and stop the program
            save_contacts(contacts)
            print("Contacts saved. Goodbye!")
            break
        elif choice == "1":
            add_contact_menu(contacts)
        elif choice == "2":
            list_contacts_menu(contacts)
        elif choice == "3":
            search_menu(contacts)
        elif choice == "4":
            edit_contact_menu(contacts)
        elif choice == "5":
            delete_contact_menu(contacts)
        elif choice == "6":
            export_menu(contacts)
        else:
            print("Invalid choice, please enter a number from the menu.")


if __name__ == "__main__":
    main()