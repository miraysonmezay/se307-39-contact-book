from src.contacts import next_id, add_contact, search_contacts, update_contact, delete_contact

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

#Update an existing contact
assert update_contact(contacts, "3", "Gale H.", ["0555 000 00 09"], "gale@panem.test", ["Hunters"]) == True
assert contacts["3"]["name"] == "Gale H."
assert contacts["3"]["phones"] == ["0555 000 00 09"]
assert contacts["3"]["groups"] == ["Hunters"]
assert list(search_contacts(contacts, "gale h.").keys()) == ["3"]


# Update a contact that does not exist
assert update_contact(contacts, "99", "Nobody", ["0555 000 00 99"], "nobody@panem.test", []) == False
assert len(contacts) == 3


# Delete a contact
assert delete_contact(contacts, "2") == True
assert "2" not in contacts
assert list(contacts.keys()) == ["1", "3"]


# Delete a contact that does not exist (or was already deleted)
assert delete_contact(contacts, "2") == False
assert len(contacts) == 2


# A new contact gets a new ID, the deleted ID "2" is not used again
assert next_id(contacts) == "4"

print("All contact tests passed!")