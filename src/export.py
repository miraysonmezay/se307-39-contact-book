import csv
import os



def export_to_csv(contacts, path):
    """Write all contacts to a CSV file that can be opened in Excel.
    Return the number of contacts that were written."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["ID", "Name", "Phones", "E-mail", "Groups", "Birthday"])
        for contact_id, contact in contacts.items():
            writer.writerow([
                contact_id,
                contact["name"],
                ", ".join(contact["phones"]),
                contact["email"],
                ", ".join(contact["groups"]),
                contact["birthday"],
            ])
    return len(contacts)