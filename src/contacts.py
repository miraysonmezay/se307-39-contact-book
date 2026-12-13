def next_id(contacts):
    """Return a new ID that is one bigger than the biggest existing ID."""
    biggest = 0
    for key in contacts:
        if int(key) > biggest:
            biggest = int(key)
    return str(biggest + 1)


def add_contact(contacts, name, phones,email, groups, birthday=""):
    """Add a new contact to the dictionary and return its ID."""
    contact_id = next_id(contacts)
    contacts[contact_id] = {
        "name": name,
        "phones": phones,
        "email": email,
        "groups": groups,
        "birthday": birthday,
    }
    return contact_id