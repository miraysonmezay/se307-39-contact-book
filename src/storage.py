import json
import os

DATA_FILE = os.path.join("data", "contacts.json")

def load_contacts(path=DATA_FILE) :
    """Read contacts from the JSON file and return them as a dictionary."""
    if not os.path.exists(path):
        return{}
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_contacts(contacts, path=DATA_FILE):
    """Write the contacts dictionary to the JSON file."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=4)