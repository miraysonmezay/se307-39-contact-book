"""Load and save the contacts dictionary as a JSON file."""

import json
import os

# os.path.join builds the path correctly on Windows, macOS and Linux
DATA_FILE = os.path.join("data", "contacts.json")


def load_contacts(path=DATA_FILE):
    """Read contacts from the JSON file and return them as a dictionary."""
    # The first time the program runs there is no file yet: start empty
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_contacts(contacts, path=DATA_FILE):
    """Write the contacts dictionary to the JSON file."""
    # Create the "data" folder if it does not exist yet
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        # ensure_ascii=False keeps Turkish letters readable in the file,
        # indent=4 makes the file easy to read
        json.dump(contacts, file, ensure_ascii=False, indent=4)