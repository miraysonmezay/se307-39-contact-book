"""Check e-mail addresses and phone numbers using only string methods."""


def is_valid_email(email):
    """Check an e-mail address using only string methods."""
    email = email.strip()
    # There must be exactly one @ and no spaces inside the address
    if " " in email or email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if local == "" or domain == "":
        return False
    if "." not in domain or ".." in domain:
        return False
    if domain.startswith(".") or domain.endswith("."):
        return False
    return True


def is_valid_phone(phone):
    """Check a phone number: an optional + at the start, then 10-15 digits."""
    phone = phone.strip()
    # Remove spaces, dashes and brackets, which are allowed in phone numbers
    for char in " -()":
        phone = phone.replace(char, "")
    if phone.startswith("+"):
        phone = phone[1:]
    return phone.isdigit() and 10 <= len(phone) <= 15