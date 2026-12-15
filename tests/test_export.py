import csv
import os


from src.contacts import add_contact
from src.export import export_to_csv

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


print("All export tests passed!")