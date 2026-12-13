from src.contacts import next_id, add_contact, search_contacts

# Build a small test contact book with add_contact
contacts = {}
add_contact(contacts, "Katniss Everdeen", ["+905550000001"], "katniss@panem.test", ["Friends"])
add_contact(contacts, "Primrose Everdeen", ["+905550000002"], "prim@panem.test", ["Family"])
add_contact(contacts, "Gale Hawthorne", ["0555 000 00 03"], "gale@district12.test", ["Friends", "Hunters"])

# IDs
assert list(contacts.keys()) == ["1", "2", "3"]
assert next_id(contacts) == "4"
assert next_id({}) == "1"

# Search in all fields
assert list(search_contacts(contacts, "everdeen").keys()) == ["1", "2"]
assert list(search_contacts(contacts, "EVERDEEN").keys()) == ["1", "2"]   # not case sensitive
assert list(search_contacts(contacts, "friends").keys()) == ["1", "3"]    # found by group

# Search in one field
assert list(search_contacts(contacts, "district12", "email").keys()) == ["3"]
assert list(search_contacts(contacts, "district12", "name").keys()) == []
assert list(search_contacts(contacts, "0002", "phone").keys()) == ["2"]
assert list(search_contacts(contacts, "hunt", "group").keys()) == ["3"]   # part of a word

# No result
assert search_contacts(contacts, "haymitch") == {}

print("All contact tests passed!")