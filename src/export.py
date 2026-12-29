"""Export contacts to a CSV file (for Excel) or a vCard file (for phones)."""

import csv
import os


def export_to_csv(contacts, path):
    """Write all contacts to a CSV file that can be opened in Excel.
    Return the number of contacts that were written."""
    # Create the "exports" folder if it does not exist yet
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # newline="" stops empty lines between the rows on Windows,
    # utf-8-sig lets Excel show Turkish letters correctly
    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        # Excel in Turkish expects ";" between columns
        writer = csv.writer(file, delimiter=";")
        # The first row holds the column names
        writer.writerow(["ID", "Name", "Phones", "E-mail", "Groups", "Birthday"])
        for contact_id, contact in contacts.items():
            # Several phones or groups go into one cell, separated by commas
            writer.writerow([
                contact_id,
                contact["name"],
                ", ".join(contact["phones"]),
                contact["email"],
                ", ".join(contact["groups"]),
                contact["birthday"],])
    return len(contacts)


def split_name(name):
    """Split 'Katniss Everdeen' into ('Everdeen', 'Katniss').
    A one-word name has no family name: 'Haymitch' -> ('', 'Haymitch')."""
    # Split only once, from the right: "Mary Jane Watson" -> ["Mary Jane", "Watson"]
    parts = name.strip().rsplit(" ", 1)
    if len(parts) == 2:
        return parts[1], parts[0]
    return "", parts[0]


def contact_to_vcard(contact):
    """Turn one contact into a vCard (version 3.0) text."""
    family_name, given_name = split_name(contact["name"])
    lines = ["BEGIN:VCARD", "VERSION:3.0"]
    # N holds "family name;given name", FN holds the full name
    lines.append(f"N:{family_name};{given_name};;;")
    lines.append(f"FN:{contact['name']}")
    # Every phone number gets its own TEL line
    for phone in contact["phones"]:
        lines.append(f"TEL;TYPE=CELL:{phone}")
    lines.append(f"EMAIL;TYPE=INTERNET:{contact['email']}")
    # Groups and birthday are only written when the contact has them
    if len(contact["groups"]) > 0:
        lines.append("CATEGORIES:" + ",".join(contact["groups"]))
    if contact["birthday"] != "":
        lines.append(f"BDAY:{contact['birthday']}")
    lines.append("END:VCARD")
    # vCard files use Windows-style line endings
    return "\r\n".join(lines) + "\r\n"


def export_to_vcard(contacts, path):
    """Write all contacts to one .vcf file that phones and e-mail programs can import.
    Return the number of contacts that were written."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # newline="" keeps the "\r\n" line endings exactly as they are
    with open(path, "w", encoding="utf-8", newline="") as file:
        # All contacts go into the same file, one card after another
        for contact in contacts.values():
            file.write(contact_to_vcard(contact))
    return len(contacts)