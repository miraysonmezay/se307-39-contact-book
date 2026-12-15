import csv
import os


from src.contacts import add_contact
from src.export import export_to_csv, export_to_vcard, contact_to_vcard, split_name

TEST_FILE = os.path.join("tests", "export_test.csv")

contacts = {}
add_contact(contacts, "Katniss Everdeen", ["+905550000001"], "katniss@panem.test", ["Friends"])
add_contact(contacts, "Gale Hawthorne", ["0555 000 00 03", "0555 000 00 04"], "gale@district12.test", ["Friends", "Hunters"])


# Export and check the number of contacts
assert export_to_csv(contacts, TEST_FILE) == 2
assert os.path.exists(TEST_FILE)


#Read the file back and check its content
with open(TEST_FILE, "r", newline="", encoding="utf-8-sig") as file:
    rows = list(csv.reader(file, delimiter=";"))


assert len(rows) == 3
assert rows[0] == ["ID", "Name", "Phones", "E-mail", "Groups", "Birthday"]
assert rows [1][1] == "Katniss Everdeen"
assert rows [2][2] == "0555 000 00 03, 0555 000 00 04"
assert rows [2][4] == "Friends, Hunters" 


#Export an empty contact book: only the header row
assert export_to_csv({}, TEST_FILE) == 0

# Clean up
os.remove(TEST_FILE)


# --- vCard ---


# Split a name into family name and given name
assert split_name("Katniss Everdeen") == ("Everdeen", "Katniss")
assert split_name("Haymitch") == ("", "Haymitch")


# One contact with two phones and two groups
card = contact_to_vcard(contacts["2"])
assert card.startswith("BEGIN:VCARD\r\n")
assert card.endswith("END:VCARD\r\n")
assert "N:Hawthorne;Gale;;;" in card
assert "FN:Gale Hawthorne" in card
assert card.count("TEL;TYPE=CELL:") == 2
assert "EMAIL;TYPE=INTERNET:gale@district12.test" in card
assert "CATEGORIES:Friends,Hunters" in card
assert "BDAY" not in card

# A one-word name with a birthday and no groups 
haymitch = {"name": "Haymitch", "phones": ["0555 000 00 05"], 
            "email": "haymitch@district12.test", "groups": [], "birthday": "1970-05-05"}
card = contact_to_vcard(haymitch)
assert "N:;Haymitch;;;" in card
assert "BDAY:1970-05-05" in card
assert "CATEGORIES" not in card


# Write a .vcf file with all contacts
VCF_FILE = os.path.join("tests", "export_test.vcf")
assert export_to_vcard(contacts, VCF_FILE) == 2
with open(VCF_FILE, "r", encoding="utf-8", newline="") as file:
    text = file.read()
assert text.count("BEGIN:VCARD") == 2
assert text.count("END:VCARD") == 2
os.remove(VCF_FILE)


print("All export tests passed!")