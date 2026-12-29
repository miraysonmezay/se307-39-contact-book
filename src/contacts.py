"""Functions that work on the contacts dictionary: add, search, update and delete."""


def next_id(contacts):
    """Return a new ID that is one bigger than the biggest existing ID."""
    biggest = 0
    for key in contacts:
        # Compare as numbers: as text, "10" would be smaller than "9"
        if int(key) > biggest:
            biggest = int(key)
    return str(biggest + 1)


def add_contact(contacts, name, phones, email, groups, birthday=""):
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


def contact_matches(contact, query, field):
    """Check if the chosen field (or every field) of a contact contains the query."""
    # Collect the texts to search in, depending on the chosen field
    texts = []
    if field == "name" or field == "all":
        texts.append(contact["name"])
    if field == "phone" or field == "all":
        # phones and groups are lists, so add all of their items
        texts.extend(contact["phones"])
    if field == "email" or field == "all":
        texts.append(contact["email"])
    if field == "group" or field == "all":
        texts.extend(contact["groups"])
    if field == "birthday" or field == "all":
        texts.append(contact["birthday"])

    # "in" also finds part of a word, for example "ever" in "everdeen"
    for text in texts:
        if query in text.lower():
            return True
    return False


def search_contacts(contacts, query, field="all"):
    """Return a dictionary with the contacts that match the query."""
    # Lower case, so that "KATNISS" and "katniss" give the same result
    query = query.strip().lower()
    results = {}
    for contact_id, contact in contacts.items():
        if contact_matches(contact, query, field):
            results[contact_id] = contact
    return results


def update_contact(contacts, contact_id, name, phones, email, groups):
    """Change the details of an existing contact.
    Return True if it worked, False if there is no contact with this ID."""
    if contact_id not in contacts:
        return False
    # contact is the same dictionary that is inside contacts, not a copy,
    # so the changes below are kept in contacts
    contact = contacts[contact_id]
    contact["name"] = name
    contact["phones"] = phones
    contact["email"] = email
    contact["groups"] = groups
    return True


def delete_contact(contacts, contact_id):
    """Remove a contact.
    Return True if it was deleted, False if there is no contact with this ID."""
    if contact_id not in contacts:
        return False
    del contacts[contact_id]
    return True