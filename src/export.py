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
                contact["birthday"],])
    return len(contacts)

def split_name(name):
    """Split 'Katniss Everdeen' into ('Everdeen', 'Katniss').
    A one-word name has no family name: 'Haymitch' -> ('', 'Haymitch')."""
    parts = name.strip().rsplit(" ", 1)
    if len(parts) == 2:
        return parts[1], parts[0]
    return "", parts[0]


def contact_to_vcard(contact):
    """Turn one contact into a vCard (version 3.0) text."""
    family_name, given_name = split_name(contact["name"])
    lines = ["BEGIN:VCARD", "VERSION:3.0"]
    lines.append(f"N:{family_name};{given_name};;;")
    lines.append(f"FN:{contact['name']}")
    for phone in contact["phones"]:
        lines.append(f"TEL;TYPE=CELL:{phone}")
    lines.append(f"EMAIL;TYPE=INTERNET:{contact['email']}")
    if len(contact["groups"]) > 0:
        lines.append("CATEGORIES:" + ",".join(contact["groups"]))
    if contact["birthday"] != "":
        lines.append(f"BDAY:{contact['birthday']}")
    lines.append("END:VCARD")
    return "\r\n".join(lines) + "\r\n"


def export_to_vcard(contacts, path):
    """Write all contacts to one .vcf file that phones and e-mail programs can import.
    Return the number of contacts that were written."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as file:
        for contact in contacts.values():
            file.write(contact_to_vcard(contact))
    return len(contacts)