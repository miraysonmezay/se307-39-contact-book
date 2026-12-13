from src.validation import is_valid_email, is_valid_phone


# Valid e-mail addresses
assert is_valid_email("katniss.everdeen@panem.test") == True
assert is_valid_email("  prim@panem.test  ") == True

# Invalid e-mail addresses
assert is_valid_email("katniss.panem.test") == False                # no @
assert is_valid_email("katniss@@panem.test") == False               # two @
assert is_valid_email("@panem.test") == False                       # nothing before @
assert is_valid_email("katniss@panem") == False                     # no dot in domain
assert is_valid_email("katniss@.test") == False                      # domain starts with a dot
assert is_valid_email("kat niss@panem.test") == False               # space inside

# Valid phone numbers
assert is_valid_phone("+905550000001") == True
assert is_valid_phone("0555 000 00 01") == True
assert is_valid_phone("(0212) 000-00-01") == True

# Invalid phone numbers
assert is_valid_phone("12345") == False                             # too short
assert is_valid_phone("0555abc0001") == False                       # letters
assert is_valid_phone("") == False                                  # empty
assert is_valid_phone("++905550000001") == False                    # two plus signs

print("All validation tests passed!")