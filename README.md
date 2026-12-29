# Contact Book with Search

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-39 · **Working as:** Individual  
**Presentation video:** VIDEO_LINK

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Miray Sönmezay | 230206012 | @miraysonmezay |

## What the project does

Contact Book is a console program written in Python. It stores contacts with their name,
one or more phone numbers, an e-mail address and groups (for example *Family* or *Friends*)
in a JSON file, so nothing is lost when the program is closed. It is meant for anyone who
wants a simple, offline address book that runs in the terminal.

Features:

- **Add** a contact. E-mail addresses and phone numbers are checked with string methods
  (`strip`, `count`, `split`, `replace`, `isdigit`, ...). Leaving the name empty cancels.
- **List** all contacts.
- **Search by any field**: in all fields at once, or only in name, phone, e-mail or group.
  The search is not case sensitive and also finds part of a word (`ever` finds *Everdeen*).
- **Edit** a contact. Every value is shown in [brackets]; pressing Enter keeps it.
- **Delete** a contact after a confirmation question.
- **Export** all contacts to a **CSV** file (opens in Excel) or to a **vCard** (`.vcf`)
  file that phones and e-mail programs can import. *(vCard export is the optional extension.)*

## How to install and run

**Requirements:** Python 3 (tested with Python 3.13). No external packages are needed;
the project only uses the Python standard library (`json`, `os`, `csv`).

```bash
git clone https://github.com/miraysonmezay/se307-39-contact-book.git
cd se307-39-contact-book
python main.py
```

On macOS and Linux, use `python3` instead of `python`.

> Run the program from the main project folder (`se307-39-contact-book`), because it reads
> and saves the contacts in `data/contacts.json`, relative to that folder.

Use the menu by typing a number and pressing Enter. `0` saves and exits.

### Running the tests

From the main project folder:

```bash
python -m tests.test_validation
python -m tests.test_contacts
python -m tests.test_export
```

Each test file prints a "passed" message when all its checks succeed.

## Example output

Searching for `ever` in all fields:

```
--- Search ---
Where do you want to search?
1. All fields
2. Name
3. Phone
4. E-mail
5. Group
Your choice (press Enter for all fields):
Search for: ever
2 contact(s) found:
[1] Katniss Everdeen
    Phones:     +905550000001
    E-mail:     katniss.everdeen@panem.test
    Groups: Friends
    Birthday: 2000-01-01
[2] Primrose Everdeen
    Phones:     +905550000002
    E-mail:     primrose.everdeen@panem.test
    Groups: Family
    Birthday: 2000-01-02
```

## Data

| Data / file | Source | Licence / terms of use |
|---|---|---|
| `data/contacts.json` | Created by me as test data | – |

> No real people's personal data, passwords or health records are stored. The sample
> contacts use names of fictional characters, e-mail addresses on the reserved `.test`
> domain and placeholder phone numbers.

## Folder structure

```
├── README.md
├── requirements.txt        # no external packages are needed
├── main.py                 # entry point: menu, questions and messages for the user
├── src/
│   ├── storage.py          # load and save the contacts as JSON
│   ├── validation.py       # e-mail and phone checks with string methods
│   ├── contacts.py         # add, search, update and delete contacts
│   └── export.py           # export to CSV and vCard
├── tests/
│   ├── test_validation.py  # tests for e-mail and phone checks
│   ├── test_contacts.py    # tests for adding, searching, updating, deleting
│   └── test_export.py      # tests for CSV and vCard export
├── data/
│   └── contacts.json       # the saved contacts (made-up test data)
└── exports/                # created when exporting; not stored in the repository
```

## Design

The program is split into files with one job each. Only `main.py` talks to the user with
`input` and `print`. The functions in `src/` only work with data, so they can be tested
without typing anything into the menu.

When the program starts, it loads the JSON file into a dictionary and shows the menu in a
loop until the user chooses `0`. All contacts are kept in one dictionary: the key is the
contact ID and the value is another dictionary with the details of that contact.

```json
"3": {
    "name": "Gale Hawthorne",
    "phones": ["+905550000003", "0555 000 00 13"],
    "email": "gale.hawthorne@district12.test",
    "groups": ["Family", "Hunters"],
    "birthday": ""
}
```

A contact can be found directly by its ID, and a dictionary can be saved as JSON without
changing its structure. The IDs are strings because JSON keys are always strings. Phones and
groups are lists because one contact can have several of them.

## Main code decisions

- **New IDs:** `next_id` adds 1 to the biggest existing ID. The IDs are compared as numbers,
  because as text `"10"` is smaller than `"9"`.
- **Validation:** an e-mail address needs exactly one `@`, text on both sides, and a dot inside
  the domain. For phone numbers, spaces, dashes and brackets are removed first; then only
  10–15 digits may be left, with an optional `+` at the start.
- **Search:** the query and the contact are both changed to lower case, and `in` checks if the
  query is part of the text. The user can search in one field or in all of them.
- **Saving:** the file is saved after every add, edit and delete, not only on exit.
- **Editing:** `ask_phones` and `ask_email` have an optional `current` value, so adding and
  editing use the same checks.
- **Deleting:** only `y` or `yes` deletes the contact. Every other answer cancels.
- **CSV export:** columns are separated with `;` because Excel with Turkish settings expects it,
  and the `utf-8-sig` encoding keeps Turkish letters correct.

## Testing

**Automatic tests:** the three test files contain 63 `assert` checks in total.

| File | Checks | What is tested |
|---|---|---|
| `test_validation.py` | 15 | valid and invalid e-mail addresses and phone numbers |
| `test_contacts.py` | 24 | IDs, adding, searching, updating and deleting |
| `test_export.py` | 24 | content of the CSV and vCard files |

**Tests by hand in the menu:**

| Input | Expected and actual result |
|---|---|
| Phone number `12345` | Rejected, the program asks again |
| E-mail `gale@@panem` | Rejected, the program asks again |
| Search for `ever` in all fields | Finds Katniss and Primrose |
| Empty search text | "Search text cannot be empty." |
| Search field `0` | "Invalid choice." |
| Export format `3` | "Invalid choice." |
| Export to CSV, open in Excel | Every value is in its own column |
| Clone into an empty folder and run | The program starts and loads 4 contacts |

**Problems found and fixed:**

- The export test failed because the test read the CSV file with `:` instead of `;`. Printing
  the first row showed that the whole header was in one cell.
- The program first closed without any output, because `main()` was indented and had become
  part of `show_menu()`.
- The edit menu passed `contact` instead of `contacts` to `update_contact`. Nothing would have
  changed, but the program would still have printed "updated". The menu now checks the
  returned `True` or `False`.
- At first there was no way to leave the "Add contact" screen. Now an empty name cancels.

## Limitations

- A birthday cannot be entered or changed in the menu; it can only be written in the JSON file.
- When editing, it is not possible to remove all groups of a contact, because Enter keeps them.
- Phone search depends on how the number was typed: `05550000013` does not find `0555 000 00 13`.
- Excel shows a single phone number as a number (`9.06E+11`). The CSV file itself is correct.
- If the JSON file is damaged, the program stops with an error.
- Finding duplicate contacts and birthday reminders were optional and are not included.

## Who did what

| Member | Contribution | Main files / parts |
|---|---|---|
| Miray Sönmezay (@miraysonmezay) | Whole project: code, tests, README and video | All files |

This is an individual project; every commit was made from my own GitHub account.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance; suggesting the program structure and the code for each step; explaining Python concepts; reviewing my code and finding bugs; writing most comments and docstrings; drafting this README | All files. I typed the program code myself following the suggested code, then ran, tested and debugged it. |
| autopep8 | Formatting the code | `src/contacts.py` |# Contact Book with Search

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-39 · **Working as:** Individual  
**Presentation video:** VIDEO_LINK

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Miray Sönmezay | 230206012 | @miraysonmezay |

## What the project does

Contact Book is a console program written in Python. It stores contacts with their name,
one or more phone numbers, an e-mail address and groups (for example *Family* or *Friends*)
in a JSON file, so nothing is lost when the program is closed. It is meant for anyone who
wants a simple, offline address book that runs in the terminal.

Features:

- **Add** a contact. E-mail addresses and phone numbers are checked with string methods
  (`strip`, `count`, `split`, `replace`, `isdigit`, ...). Leaving the name empty cancels.
- **List** all contacts.
- **Search by any field**: in all fields at once, or only in name, phone, e-mail or group.
  The search is not case sensitive and also finds part of a word (`ever` finds *Everdeen*).
- **Edit** a contact. Every value is shown in [brackets]; pressing Enter keeps it.
- **Delete** a contact after a confirmation question.
- **Export** all contacts to a **CSV** file (opens in Excel) or to a **vCard** (`.vcf`)
  file that phones and e-mail programs can import. *(vCard export is the optional extension.)*

## How to install and run

**Requirements:** Python 3 (tested with Python 3.13). No external packages are needed;
the project only uses the Python standard library (`json`, `os`, `csv`).

```bash
git clone https://github.com/miraysonmezay/se307-39-contact-book.git
cd se307-39-contact-book
python main.py
```

On macOS and Linux, use `python3` instead of `python`.

> Run the program from the main project folder (`se307-39-contact-book`), because it reads
> and saves the contacts in `data/contacts.json`, relative to that folder.

Use the menu by typing a number and pressing Enter. `0` saves and exits.

### Running the tests

From the main project folder:

```bash
python -m tests.test_validation
python -m tests.test_contacts
python -m tests.test_export
```

Each test file prints a "passed" message when all its checks succeed.

## Example output

Searching for `ever` in all fields:

```
--- Search ---
Where do you want to search?
1. All fields
2. Name
3. Phone
4. E-mail
5. Group
Your choice (press Enter for all fields):
Search for: ever
2 contact(s) found:
[1] Katniss Everdeen
    Phones:     +905550000001
    E-mail:     katniss.everdeen@panem.test
    Groups: Friends
    Birthday: 2000-01-01
[2] Primrose Everdeen
    Phones:     +905550000002
    E-mail:     primrose.everdeen@panem.test
    Groups: Family
    Birthday: 2000-01-02
```

## Data

| Data / file | Source | Licence / terms of use |
|---|---|---|
| `data/contacts.json` | Created by me as test data | – |

> No real people's personal data, passwords or health records are stored. The sample
> contacts use names of fictional characters, e-mail addresses on the reserved `.test`
> domain and placeholder phone numbers.

## Folder structure

```
├── README.md
├── requirements.txt        # no external packages are needed
├── main.py                 # entry point: menu, questions and messages for the user
├── src/
│   ├── storage.py          # load and save the contacts as JSON
│   ├── validation.py       # e-mail and phone checks with string methods
│   ├── contacts.py         # add, search, update and delete contacts
│   └── export.py           # export to CSV and vCard
├── tests/
│   ├── test_validation.py  # tests for e-mail and phone checks
│   ├── test_contacts.py    # tests for adding, searching, updating, deleting
│   └── test_export.py      # tests for CSV and vCard export
├── data/
│   └── contacts.json       # the saved contacts (made-up test data)
└── exports/                # created when exporting; not stored in the repository
```

## Design

The program is split into files with one job each. Only `main.py` talks to the user with
`input` and `print`. The functions in `src/` only work with data, so they can be tested
without typing anything into the menu.

When the program starts, it loads the JSON file into a dictionary and shows the menu in a
loop until the user chooses `0`. All contacts are kept in one dictionary: the key is the
contact ID and the value is another dictionary with the details of that contact.

```json
"3": {
    "name": "Gale Hawthorne",
    "phones": ["+905550000003", "0555 000 00 13"],
    "email": "gale.hawthorne@district12.test",
    "groups": ["Family", "Hunters"],
    "birthday": ""
}
```

A contact can be found directly by its ID, and a dictionary can be saved as JSON without
changing its structure. The IDs are strings because JSON keys are always strings. Phones and
groups are lists because one contact can have several of them.

## Main code decisions

- **New IDs:** `next_id` adds 1 to the biggest existing ID. The IDs are compared as numbers,
  because as text `"10"` is smaller than `"9"`.
- **Validation:** an e-mail address needs exactly one `@`, text on both sides, and a dot inside
  the domain. For phone numbers, spaces, dashes and brackets are removed first; then only
  10–15 digits may be left, with an optional `+` at the start.
- **Search:** the query and the contact are both changed to lower case, and `in` checks if the
  query is part of the text. The user can search in one field or in all of them.
- **Saving:** the file is saved after every add, edit and delete, not only on exit.
- **Editing:** `ask_phones` and `ask_email` have an optional `current` value, so adding and
  editing use the same checks.
- **Deleting:** only `y` or `yes` deletes the contact. Every other answer cancels.
- **CSV export:** columns are separated with `;` because Excel with Turkish settings expects it,
  and the `utf-8-sig` encoding keeps Turkish letters correct.

## Testing

**Automatic tests:** the three test files contain 63 `assert` checks in total.

| File | Checks | What is tested |
|---|---|---|
| `test_validation.py` | 15 | valid and invalid e-mail addresses and phone numbers |
| `test_contacts.py` | 24 | IDs, adding, searching, updating and deleting |
| `test_export.py` | 24 | content of the CSV and vCard files |

**Tests by hand in the menu:**

| Input | Expected and actual result |
|---|---|
| Phone number `12345` | Rejected, the program asks again |
| E-mail `gale@@panem` | Rejected, the program asks again |
| Search for `ever` in all fields | Finds Katniss and Primrose |
| Empty search text | "Search text cannot be empty." |
| Search field `0` | "Invalid choice." |
| Export format `3` | "Invalid choice." |
| Export to CSV, open in Excel | Every value is in its own column |
| Clone into an empty folder and run | The program starts and loads 4 contacts |

**Problems found and fixed:**

- The export test failed because the test read the CSV file with `:` instead of `;`. Printing
  the first row showed that the whole header was in one cell.
- The program first closed without any output, because `main()` was indented and had become
  part of `show_menu()`.
- The edit menu passed `contact` instead of `contacts` to `update_contact`. Nothing would have
  changed, but the program would still have printed "updated". The menu now checks the
  returned `True` or `False`.
- At first there was no way to leave the "Add contact" screen. Now an empty name cancels.

## Limitations

- A birthday cannot be entered or changed in the menu; it can only be written in the JSON file.
- When editing, it is not possible to remove all groups of a contact, because Enter keeps them.
- Phone search depends on how the number was typed: `05550000013` does not find `0555 000 00 13`.
- Excel shows a single phone number as a number (`9.06E+11`). The CSV file itself is correct.
- If the JSON file is damaged, the program stops with an error.
- Finding duplicate contacts and birthday reminders were optional and are not included.

## Who did what

| Member | Contribution | Main files / parts |
|---|---|---|
| Miray Sönmezay (@miraysonmezay) | Whole project: code, tests, README and video | All files |

This is an individual project; every commit was made from my own GitHub account.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance; suggesting the program structure and the code for each step; explaining Python concepts; reviewing my code and finding bugs; writing most comments and docstrings; drafting this README | All files. I typed the program code myself following the suggested code, then ran, tested and debugged it. |
| autopep8 | Formatting the code | `src/contacts.py` |# Contact Book with Search

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-39 · **Working as:** Individual  
**Presentation video:** VIDEO_LINK

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Miray Sönmezay | 230206012 | @miraysonmezay |

## What the project does

Contact Book is a console program written in Python. It stores contacts with their name,
one or more phone numbers, an e-mail address and groups (for example *Family* or *Friends*)
in a JSON file, so nothing is lost when the program is closed. It is meant for anyone who
wants a simple, offline address book that runs in the terminal.

Features:

- **Add** a contact. E-mail addresses and phone numbers are checked with string methods
  (`strip`, `count`, `split`, `replace`, `isdigit`, ...). Leaving the name empty cancels.
- **List** all contacts.
- **Search by any field**: in all fields at once, or only in name, phone, e-mail or group.
  The search is not case sensitive and also finds part of a word (`ever` finds *Everdeen*).
- **Edit** a contact. Every value is shown in [brackets]; pressing Enter keeps it.
- **Delete** a contact after a confirmation question.
- **Export** all contacts to a **CSV** file (opens in Excel) or to a **vCard** (`.vcf`)
  file that phones and e-mail programs can import. *(vCard export is the optional extension.)*

## How to install and run

**Requirements:** Python 3 (tested with Python 3.13). No external packages are needed;
the project only uses the Python standard library (`json`, `os`, `csv`).

```bash
git clone https://github.com/miraysonmezay/se307-39-contact-book.git
cd se307-39-contact-book
python main.py
```

On macOS and Linux, use `python3` instead of `python`.

> Run the program from the main project folder (`se307-39-contact-book`), because it reads
> and saves the contacts in `data/contacts.json`, relative to that folder.

Use the menu by typing a number and pressing Enter. `0` saves and exits.

### Running the tests

From the main project folder:

```bash
python -m tests.test_validation
python -m tests.test_contacts
python -m tests.test_export
```

Each test file prints a "passed" message when all its checks succeed.

## Example output

Searching for `ever` in all fields:

```
--- Search ---
Where do you want to search?
1. All fields
2. Name
3. Phone
4. E-mail
5. Group
Your choice (press Enter for all fields):
Search for: ever
2 contact(s) found:
[1] Katniss Everdeen
    Phones:     +905550000001
    E-mail:     katniss.everdeen@panem.test
    Groups: Friends
    Birthday: 2000-01-01
[2] Primrose Everdeen
    Phones:     +905550000002
    E-mail:     primrose.everdeen@panem.test
    Groups: Family
    Birthday: 2000-01-02
```

## Data

| Data / file | Source | Licence / terms of use |
|---|---|---|
| `data/contacts.json` | Created by me as test data | – |

> No real people's personal data, passwords or health records are stored. The sample
> contacts use names of fictional characters, e-mail addresses on the reserved `.test`
> domain and placeholder phone numbers.

## Folder structure

```
├── README.md
├── requirements.txt        # no external packages are needed
├── main.py                 # entry point: menu, questions and messages for the user
├── src/
│   ├── storage.py          # load and save the contacts as JSON
│   ├── validation.py       # e-mail and phone checks with string methods
│   ├── contacts.py         # add, search, update and delete contacts
│   └── export.py           # export to CSV and vCard
├── tests/
│   ├── test_validation.py  # tests for e-mail and phone checks
│   ├── test_contacts.py    # tests for adding, searching, updating, deleting
│   └── test_export.py      # tests for CSV and vCard export
├── data/
│   └── contacts.json       # the saved contacts (made-up test data)
└── exports/                # created when exporting; not stored in the repository
```

## Design

The program is split into files with one job each. Only `main.py` talks to the user with
`input` and `print`. The functions in `src/` only work with data, so they can be tested
without typing anything into the menu.

When the program starts, it loads the JSON file into a dictionary and shows the menu in a
loop until the user chooses `0`. All contacts are kept in one dictionary: the key is the
contact ID and the value is another dictionary with the details of that contact.

```json
"3": {
    "name": "Gale Hawthorne",
    "phones": ["+905550000003", "0555 000 00 13"],
    "email": "gale.hawthorne@district12.test",
    "groups": ["Family", "Hunters"],
    "birthday": ""
}
```

A contact can be found directly by its ID, and a dictionary can be saved as JSON without
changing its structure. The IDs are strings because JSON keys are always strings. Phones and
groups are lists because one contact can have several of them.

## Main code decisions

- **New IDs:** `next_id` adds 1 to the biggest existing ID. The IDs are compared as numbers,
  because as text `"10"` is smaller than `"9"`.
- **Validation:** an e-mail address needs exactly one `@`, text on both sides, and a dot inside
  the domain. For phone numbers, spaces, dashes and brackets are removed first; then only
  10–15 digits may be left, with an optional `+` at the start.
- **Search:** the query and the contact are both changed to lower case, and `in` checks if the
  query is part of the text. The user can search in one field or in all of them.
- **Saving:** the file is saved after every add, edit and delete, not only on exit.
- **Editing:** `ask_phones` and `ask_email` have an optional `current` value, so adding and
  editing use the same checks.
- **Deleting:** only `y` or `yes` deletes the contact. Every other answer cancels.
- **CSV export:** columns are separated with `;` because Excel with Turkish settings expects it,
  and the `utf-8-sig` encoding keeps Turkish letters correct.

## Testing

**Automatic tests:** the three test files contain 63 `assert` checks in total.

| File | Checks | What is tested |
|---|---|---|
| `test_validation.py` | 15 | valid and invalid e-mail addresses and phone numbers |
| `test_contacts.py` | 24 | IDs, adding, searching, updating and deleting |
| `test_export.py` | 24 | content of the CSV and vCard files |

**Tests by hand in the menu:**

| Input | Expected and actual result |
|---|---|
| Phone number `12345` | Rejected, the program asks again |
| E-mail `gale@@panem` | Rejected, the program asks again |
| Search for `ever` in all fields | Finds Katniss and Primrose |
| Empty search text | "Search text cannot be empty." |
| Search field `0` | "Invalid choice." |
| Export format `3` | "Invalid choice." |
| Export to CSV, open in Excel | Every value is in its own column |
| Clone into an empty folder and run | The program starts and loads 4 contacts |

**Problems found and fixed:**

- The export test failed because the test read the CSV file with `:` instead of `;`. Printing
  the first row showed that the whole header was in one cell.
- The program first closed without any output, because `main()` was indented and had become
  part of `show_menu()`.
- The edit menu passed `contact` instead of `contacts` to `update_contact`. Nothing would have
  changed, but the program would still have printed "updated". The menu now checks the
  returned `True` or `False`.
- At first there was no way to leave the "Add contact" screen. Now an empty name cancels.

## Limitations

- A birthday cannot be entered or changed in the menu; it can only be written in the JSON file.
- When editing, it is not possible to remove all groups of a contact, because Enter keeps them.
- Phone search depends on how the number was typed: `05550000013` does not find `0555 000 00 13`.
- Excel shows a single phone number as a number (`9.06E+11`). The CSV file itself is correct.
- If the JSON file is damaged, the program stops with an error.
- Finding duplicate contacts and birthday reminders were optional and are not included.

## Who did what

| Member | Contribution | Main files / parts |
|---|---|---|
| Miray Sönmezay (@miraysonmezay) | Whole project: code, tests, README and video | All files |

This is an individual project; every commit was made from my own GitHub account.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance; suggesting the program structure and the code for each step; explaining Python concepts; reviewing my code and finding bugs; writing most comments and docstrings; drafting this README | All files. I typed the program code myself following the suggested code, then ran, tested and debugged it. |
| autopep8 | Formatting the code | `src/contacts.py` |# Contact Book with Search

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-39 · **Working as:** Individual  
**Presentation video:** VIDEO_LINK

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Miray Sönmezay | 230206012 | @miraysonmezay |

## What the project does

Contact Book is a console program written in Python. It stores contacts with their name,
one or more phone numbers, an e-mail address and groups (for example *Family* or *Friends*)
in a JSON file, so nothing is lost when the program is closed. It is meant for anyone who
wants a simple, offline address book that runs in the terminal.

Features:

- **Add** a contact. E-mail addresses and phone numbers are checked with string methods
  (`strip`, `count`, `split`, `replace`, `isdigit`, ...). Leaving the name empty cancels.
- **List** all contacts.
- **Search by any field**: in all fields at once, or only in name, phone, e-mail or group.
  The search is not case sensitive and also finds part of a word (`ever` finds *Everdeen*).
- **Edit** a contact. Every value is shown in [brackets]; pressing Enter keeps it.
- **Delete** a contact after a confirmation question.
- **Export** all contacts to a **CSV** file (opens in Excel) or to a **vCard** (`.vcf`)
  file that phones and e-mail programs can import. *(vCard export is the optional extension.)*

## How to install and run

**Requirements:** Python 3 (tested with Python 3.13). No external packages are needed;
the project only uses the Python standard library (`json`, `os`, `csv`).

```bash
git clone https://github.com/miraysonmezay/se307-39-contact-book.git
cd se307-39-contact-book
python main.py
```

On macOS and Linux, use `python3` instead of `python`.

> Run the program from the main project folder (`se307-39-contact-book`), because it reads
> and saves the contacts in `data/contacts.json`, relative to that folder.

Use the menu by typing a number and pressing Enter. `0` saves and exits.

### Running the tests

From the main project folder:

```bash
python -m tests.test_validation
python -m tests.test_contacts
python -m tests.test_export
```

Each test file prints a "passed" message when all its checks succeed.

## Example output

Searching for `ever` in all fields:

```
--- Search ---
Where do you want to search?
1. All fields
2. Name
3. Phone
4. E-mail
5. Group
Your choice (press Enter for all fields):
Search for: ever
2 contact(s) found:
[1] Katniss Everdeen
    Phones:     +905550000001
    E-mail:     katniss.everdeen@panem.test
    Groups: Friends
    Birthday: 2000-01-01
[2] Primrose Everdeen
    Phones:     +905550000002
    E-mail:     primrose.everdeen@panem.test
    Groups: Family
    Birthday: 2000-01-02
```

## Data

| Data / file | Source | Licence / terms of use |
|---|---|---|
| `data/contacts.json` | Created by me as test data | – |

> No real people's personal data, passwords or health records are stored. The sample
> contacts use names of fictional characters, e-mail addresses on the reserved `.test`
> domain and placeholder phone numbers.

## Folder structure

```
├── README.md
├── requirements.txt        # no external packages are needed
├── main.py                 # entry point: menu, questions and messages for the user
├── src/
│   ├── storage.py          # load and save the contacts as JSON
│   ├── validation.py       # e-mail and phone checks with string methods
│   ├── contacts.py         # add, search, update and delete contacts
│   └── export.py           # export to CSV and vCard
├── tests/
│   ├── test_validation.py  # tests for e-mail and phone checks
│   ├── test_contacts.py    # tests for adding, searching, updating, deleting
│   └── test_export.py      # tests for CSV and vCard export
├── data/
│   └── contacts.json       # the saved contacts (made-up test data)
└── exports/                # created when exporting; not stored in the repository
```

## Design

The program is split into files with one job each. Only `main.py` talks to the user with
`input` and `print`. The functions in `src/` only work with data, so they can be tested
without typing anything into the menu.

When the program starts, it loads the JSON file into a dictionary and shows the menu in a
loop until the user chooses `0`. All contacts are kept in one dictionary: the key is the
contact ID and the value is another dictionary with the details of that contact.

```json
"3": {
    "name": "Gale Hawthorne",
    "phones": ["+905550000003", "0555 000 00 13"],
    "email": "gale.hawthorne@district12.test",
    "groups": ["Family", "Hunters"],
    "birthday": ""
}
```

A contact can be found directly by its ID, and a dictionary can be saved as JSON without
changing its structure. The IDs are strings because JSON keys are always strings. Phones and
groups are lists because one contact can have several of them.

## Main code decisions

- **New IDs:** `next_id` adds 1 to the biggest existing ID. The IDs are compared as numbers,
  because as text `"10"` is smaller than `"9"`.
- **Validation:** an e-mail address needs exactly one `@`, text on both sides, and a dot inside
  the domain. For phone numbers, spaces, dashes and brackets are removed first; then only
  10–15 digits may be left, with an optional `+` at the start.
- **Search:** the query and the contact are both changed to lower case, and `in` checks if the
  query is part of the text. The user can search in one field or in all of them.
- **Saving:** the file is saved after every add, edit and delete, not only on exit.
- **Editing:** `ask_phones` and `ask_email` have an optional `current` value, so adding and
  editing use the same checks.
- **Deleting:** only `y` or `yes` deletes the contact. Every other answer cancels.
- **CSV export:** columns are separated with `;` because Excel with Turkish settings expects it,
  and the `utf-8-sig` encoding keeps Turkish letters correct.

## Testing

**Automatic tests:** the three test files contain 63 `assert` checks in total.

| File | Checks | What is tested |
|---|---|---|
| `test_validation.py` | 15 | valid and invalid e-mail addresses and phone numbers |
| `test_contacts.py` | 24 | IDs, adding, searching, updating and deleting |
| `test_export.py` | 24 | content of the CSV and vCard files |

**Tests by hand in the menu:**

| Input | Expected and actual result |
|---|---|
| Phone number `12345` | Rejected, the program asks again |
| E-mail `gale@@panem` | Rejected, the program asks again |
| Search for `ever` in all fields | Finds Katniss and Primrose |
| Empty search text | "Search text cannot be empty." |
| Search field `0` | "Invalid choice." |
| Export format `3` | "Invalid choice." |
| Export to CSV, open in Excel | Every value is in its own column |
| Clone into an empty folder and run | The program starts and loads 4 contacts |

**Problems found and fixed:**

- The export test failed because the test read the CSV file with `:` instead of `;`. Printing
  the first row showed that the whole header was in one cell.
- The program first closed without any output, because `main()` was indented and had become
  part of `show_menu()`.
- The edit menu passed `contact` instead of `contacts` to `update_contact`. Nothing would have
  changed, but the program would still have printed "updated". The menu now checks the
  returned `True` or `False`.
- At first there was no way to leave the "Add contact" screen. Now an empty name cancels.

## Limitations

- A birthday cannot be entered or changed in the menu; it can only be written in the JSON file.
- When editing, it is not possible to remove all groups of a contact, because Enter keeps them.
- Phone search depends on how the number was typed: `05550000013` does not find `0555 000 00 13`.
- Excel shows a single phone number as a number (`9.06E+11`). The CSV file itself is correct.
- If the JSON file is damaged, the program stops with an error.
- Finding duplicate contacts and birthday reminders were optional and are not included.

## Who did what

| Member | Contribution | Main files / parts |
|---|---|---|
| Miray Sönmezay (@miraysonmezay) | Whole project: code, tests, README and video | All files |

This is an individual project; every commit was made from my own GitHub account.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance; suggesting the program structure and the code for each step; explaining Python concepts; reviewing my code and finding bugs; writing most comments and docstrings; drafting this README | All files. I typed the program code myself following the suggested code, then ran, tested and debugged it. |
| autopep8 | Formatting the code | `src/contacts.py` |# Contact Book with Search

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-39 · **Working as:** Individual  
**Presentation video:** VIDEO_LINK

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Miray Sönmezay | 230206012 | @miraysonmezay |

## What the project does

Contact Book is a console program written in Python. It stores contacts with their name,
one or more phone numbers, an e-mail address and groups (for example *Family* or *Friends*)
in a JSON file, so nothing is lost when the program is closed. It is meant for anyone who
wants a simple, offline address book that runs in the terminal.

Features:

- **Add** a contact. E-mail addresses and phone numbers are checked with string methods
  (`strip`, `count`, `split`, `replace`, `isdigit`, ...). Leaving the name empty cancels.
- **List** all contacts.
- **Search by any field**: in all fields at once, or only in name, phone, e-mail or group.
  The search is not case sensitive and also finds part of a word (`ever` finds *Everdeen*).
- **Edit** a contact. Every value is shown in [brackets]; pressing Enter keeps it.
- **Delete** a contact after a confirmation question.
- **Export** all contacts to a **CSV** file (opens in Excel) or to a **vCard** (`.vcf`)
  file that phones and e-mail programs can import. *(vCard export is the optional extension.)*

## How to install and run

**Requirements:** Python 3 (tested with Python 3.13). No external packages are needed;
the project only uses the Python standard library (`json`, `os`, `csv`).

```bash
git clone https://github.com/miraysonmezay/se307-39-contact-book.git
cd se307-39-contact-book
python main.py
```

On macOS and Linux, use `python3` instead of `python`.

> Run the program from the main project folder (`se307-39-contact-book`), because it reads
> and saves the contacts in `data/contacts.json`, relative to that folder.

Use the menu by typing a number and pressing Enter. `0` saves and exits.

### Running the tests

From the main project folder:

```bash
python -m tests.test_validation
python -m tests.test_contacts
python -m tests.test_export
```

Each test file prints a "passed" message when all its checks succeed.

## Example output

Searching for `ever` in all fields:

```
--- Search ---
Where do you want to search?
1. All fields
2. Name
3. Phone
4. E-mail
5. Group
Your choice (press Enter for all fields):
Search for: ever
2 contact(s) found:
[1] Katniss Everdeen
    Phones:     +905550000001
    E-mail:     katniss.everdeen@panem.test
    Groups: Friends
    Birthday: 2000-01-01
[2] Primrose Everdeen
    Phones:     +905550000002
    E-mail:     primrose.everdeen@panem.test
    Groups: Family
    Birthday: 2000-01-02
```

## Data

| Data / file | Source | Licence / terms of use |
|---|---|---|
| `data/contacts.json` | Created by me as test data | – |

> No real people's personal data, passwords or health records are stored. The sample
> contacts use names of fictional characters, e-mail addresses on the reserved `.test`
> domain and placeholder phone numbers.

## Folder structure

```
├── README.md
├── requirements.txt        # no external packages are needed
├── main.py                 # entry point: menu, questions and messages for the user
├── src/
│   ├── storage.py          # load and save the contacts as JSON
│   ├── validation.py       # e-mail and phone checks with string methods
│   ├── contacts.py         # add, search, update and delete contacts
│   └── export.py           # export to CSV and vCard
├── tests/
│   ├── test_validation.py  # tests for e-mail and phone checks
│   ├── test_contacts.py    # tests for adding, searching, updating, deleting
│   └── test_export.py      # tests for CSV and vCard export
├── data/
│   └── contacts.json       # the saved contacts (made-up test data)
└── exports/                # created when exporting; not stored in the repository
```

## Design

The program is split into files with one job each. Only `main.py` talks to the user with
`input` and `print`. The functions in `src/` only work with data, so they can be tested
without typing anything into the menu.

When the program starts, it loads the JSON file into a dictionary and shows the menu in a
loop until the user chooses `0`. All contacts are kept in one dictionary: the key is the
contact ID and the value is another dictionary with the details of that contact.

```json
"3": {
    "name": "Gale Hawthorne",
    "phones": ["+905550000003", "0555 000 00 13"],
    "email": "gale.hawthorne@district12.test",
    "groups": ["Family", "Hunters"],
    "birthday": ""
}
```

A contact can be found directly by its ID, and a dictionary can be saved as JSON without
changing its structure. The IDs are strings because JSON keys are always strings. Phones and
groups are lists because one contact can have several of them.

## Main code decisions

- **New IDs:** `next_id` adds 1 to the biggest existing ID. The IDs are compared as numbers,
  because as text `"10"` is smaller than `"9"`.
- **Validation:** an e-mail address needs exactly one `@`, text on both sides, and a dot inside
  the domain. For phone numbers, spaces, dashes and brackets are removed first; then only
  10–15 digits may be left, with an optional `+` at the start.
- **Search:** the query and the contact are both changed to lower case, and `in` checks if the
  query is part of the text. The user can search in one field or in all of them.
- **Saving:** the file is saved after every add, edit and delete, not only on exit.
- **Editing:** `ask_phones` and `ask_email` have an optional `current` value, so adding and
  editing use the same checks.
- **Deleting:** only `y` or `yes` deletes the contact. Every other answer cancels.
- **CSV export:** columns are separated with `;` because Excel with Turkish settings expects it,
  and the `utf-8-sig` encoding keeps Turkish letters correct.

## Testing

**Automatic tests:** the three test files contain 63 `assert` checks in total.

| File | Checks | What is tested |
|---|---|---|
| `test_validation.py` | 15 | valid and invalid e-mail addresses and phone numbers |
| `test_contacts.py` | 24 | IDs, adding, searching, updating and deleting |
| `test_export.py` | 24 | content of the CSV and vCard files |

**Tests by hand in the menu:**

| Input | Expected and actual result |
|---|---|
| Phone number `12345` | Rejected, the program asks again |
| E-mail `gale@@panem` | Rejected, the program asks again |
| Search for `ever` in all fields | Finds Katniss and Primrose |
| Empty search text | "Search text cannot be empty." |
| Search field `0` | "Invalid choice." |
| Export format `3` | "Invalid choice." |
| Export to CSV, open in Excel | Every value is in its own column |
| Clone into an empty folder and run | The program starts and loads 4 contacts |

**Problems found and fixed:**

- The export test failed because the test read the CSV file with `:` instead of `;`. Printing
  the first row showed that the whole header was in one cell.
- The program first closed without any output, because `main()` was indented and had become
  part of `show_menu()`.
- The edit menu passed `contact` instead of `contacts` to `update_contact`. Nothing would have
  changed, but the program would still have printed "updated". The menu now checks the
  returned `True` or `False`.
- At first there was no way to leave the "Add contact" screen. Now an empty name cancels.

## Limitations

- A birthday cannot be entered or changed in the menu; it can only be written in the JSON file.
- When editing, it is not possible to remove all groups of a contact, because Enter keeps them.
- Phone search depends on how the number was typed: `05550000013` does not find `0555 000 00 13`.
- Excel shows a single phone number as a number (`9.06E+11`). The CSV file itself is correct.
- If the JSON file is damaged, the program stops with an error.
- Finding duplicate contacts and birthday reminders were optional and are not included.

## Who did what

| Member | Contribution | Main files / parts |
|---|---|---|
| Miray Sönmezay (@miraysonmezay) | Whole project: code, tests, README and video | All files |

This is an individual project; every commit was made from my own GitHub account.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance; suggesting the program structure and the code for each step; explaining Python concepts; reviewing my code and finding bugs; writing most comments and docstrings; drafting this README | All files. I typed the program code myself following the suggested code, then ran, tested and debugged it. |
| autopep8 | Formatting the code | `src/contacts.py` |# Contact Book with Search

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-39 · **Working as:** Individual  
**Presentation video:** VIDEO_LINK

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Miray Sönmezay | 230206012 | @miraysonmezay |

## What the project does

Contact Book is a console program written in Python. It stores contacts with their name,
one or more phone numbers, an e-mail address and groups (for example *Family* or *Friends*)
in a JSON file, so nothing is lost when the program is closed. It is meant for anyone who
wants a simple, offline address book that runs in the terminal.

Features:

- **Add** a contact. E-mail addresses and phone numbers are checked with string methods
  (`strip`, `count`, `split`, `replace`, `isdigit`, ...). Leaving the name empty cancels.
- **List** all contacts.
- **Search by any field**: in all fields at once, or only in name, phone, e-mail or group.
  The search is not case sensitive and also finds part of a word (`ever` finds *Everdeen*).
- **Edit** a contact. Every value is shown in [brackets]; pressing Enter keeps it.
- **Delete** a contact after a confirmation question.
- **Export** all contacts to a **CSV** file (opens in Excel) or to a **vCard** (`.vcf`)
  file that phones and e-mail programs can import. *(vCard export is the optional extension.)*

## How to install and run

**Requirements:** Python 3 (tested with Python 3.13). No external packages are needed;
the project only uses the Python standard library (`json`, `os`, `csv`).

```bash
git clone https://github.com/miraysonmezay/se307-39-contact-book.git
cd se307-39-contact-book
python main.py
```

On macOS and Linux, use `python3` instead of `python`.

> Run the program from the main project folder (`se307-39-contact-book`), because it reads
> and saves the contacts in `data/contacts.json`, relative to that folder.

Use the menu by typing a number and pressing Enter. `0` saves and exits.

### Running the tests

From the main project folder:

```bash
python -m tests.test_validation
python -m tests.test_contacts
python -m tests.test_export
```

Each test file prints a "passed" message when all its checks succeed.

## Example output

Searching for `ever` in all fields:

```
--- Search ---
Where do you want to search?
1. All fields
2. Name
3. Phone
4. E-mail
5. Group
Your choice (press Enter for all fields):
Search for: ever
2 contact(s) found:
[1] Katniss Everdeen
    Phones:     +905550000001
    E-mail:     katniss.everdeen@panem.test
    Groups: Friends
    Birthday: 2000-01-01
[2] Primrose Everdeen
    Phones:     +905550000002
    E-mail:     primrose.everdeen@panem.test
    Groups: Family
    Birthday: 2000-01-02
```

## Data

| Data / file | Source | Licence / terms of use |
|---|---|---|
| `data/contacts.json` | Created by me as test data | – |

> No real people's personal data, passwords or health records are stored. The sample
> contacts use names of fictional characters, e-mail addresses on the reserved `.test`
> domain and placeholder phone numbers.

## Folder structure

```
├── README.md
├── requirements.txt        # no external packages are needed
├── main.py                 # entry point: menu, questions and messages for the user
├── src/
│   ├── storage.py          # load and save the contacts as JSON
│   ├── validation.py       # e-mail and phone checks with string methods
│   ├── contacts.py         # add, search, update and delete contacts
│   └── export.py           # export to CSV and vCard
├── tests/
│   ├── test_validation.py  # tests for e-mail and phone checks
│   ├── test_contacts.py    # tests for adding, searching, updating, deleting
│   └── test_export.py      # tests for CSV and vCard export
├── data/
│   └── contacts.json       # the saved contacts (made-up test data)
└── exports/                # created when exporting; not stored in the repository
```

## Design

The program is split into files with one job each. Only `main.py` talks to the user with
`input` and `print`. The functions in `src/` only work with data, so they can be tested
without typing anything into the menu.

When the program starts, it loads the JSON file into a dictionary and shows the menu in a
loop until the user chooses `0`. All contacts are kept in one dictionary: the key is the
contact ID and the value is another dictionary with the details of that contact.

```json
"3": {
    "name": "Gale Hawthorne",
    "phones": ["+905550000003", "0555 000 00 13"],
    "email": "gale.hawthorne@district12.test",
    "groups": ["Family", "Hunters"],
    "birthday": ""
}
```

A contact can be found directly by its ID, and a dictionary can be saved as JSON without
changing its structure. The IDs are strings because JSON keys are always strings. Phones and
groups are lists because one contact can have several of them.

## Main code decisions

- **New IDs:** `next_id` adds 1 to the biggest existing ID. The IDs are compared as numbers,
  because as text `"10"` is smaller than `"9"`.
- **Validation:** an e-mail address needs exactly one `@`, text on both sides, and a dot inside
  the domain. For phone numbers, spaces, dashes and brackets are removed first; then only
  10–15 digits may be left, with an optional `+` at the start.
- **Search:** the query and the contact are both changed to lower case, and `in` checks if the
  query is part of the text. The user can search in one field or in all of them.
- **Saving:** the file is saved after every add, edit and delete, not only on exit.
- **Editing:** `ask_phones` and `ask_email` have an optional `current` value, so adding and
  editing use the same checks.
- **Deleting:** only `y` or `yes` deletes the contact. Every other answer cancels.
- **CSV export:** columns are separated with `;` because Excel with Turkish settings expects it,
  and the `utf-8-sig` encoding keeps Turkish letters correct.

## Testing

**Automatic tests:** the three test files contain 63 `assert` checks in total.

| File | Checks | What is tested |
|---|---|---|
| `test_validation.py` | 15 | valid and invalid e-mail addresses and phone numbers |
| `test_contacts.py` | 24 | IDs, adding, searching, updating and deleting |
| `test_export.py` | 24 | content of the CSV and vCard files |

**Tests by hand in the menu:**

| Input | Expected and actual result |
|---|---|
| Phone number `12345` | Rejected, the program asks again |
| E-mail `gale@@panem` | Rejected, the program asks again |
| Search for `ever` in all fields | Finds Katniss and Primrose |
| Empty search text | "Search text cannot be empty." |
| Search field `0` | "Invalid choice." |
| Export format `3` | "Invalid choice." |
| Export to CSV, open in Excel | Every value is in its own column |
| Clone into an empty folder and run | The program starts and loads 4 contacts |

**Problems found and fixed:**

- The export test failed because the test read the CSV file with `:` instead of `;`. Printing
  the first row showed that the whole header was in one cell.
- The program first closed without any output, because `main()` was indented and had become
  part of `show_menu()`.
- The edit menu passed `contact` instead of `contacts` to `update_contact`. Nothing would have
  changed, but the program would still have printed "updated". The menu now checks the
  returned `True` or `False`.
- At first there was no way to leave the "Add contact" screen. Now an empty name cancels.

## Limitations

- A birthday cannot be entered or changed in the menu; it can only be written in the JSON file.
- When editing, it is not possible to remove all groups of a contact, because Enter keeps them.
- Phone search depends on how the number was typed: `05550000013` does not find `0555 000 00 13`.
- Excel shows a single phone number as a number (`9.06E+11`). The CSV file itself is correct.
- If the JSON file is damaged, the program stops with an error.
- Finding duplicate contacts and birthday reminders were optional and are not included.

## Who did what

| Member | Contribution | Main files / parts |
|---|---|---|
| Miray Sönmezay (@miraysonmezay) | Whole project: code, tests, README and video | All files |

This is an individual project; every commit was made from my own GitHub account.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance; suggesting the program structure and the code for each step; explaining Python concepts; reviewing my code and finding bugs; writing most comments and docstrings; drafting this README | All files. I typed the program code myself following the suggested code, then ran, tested and debugged it. |
| autopep8 | Formatting the code | `src/contacts.py` |# Contact Book with Search

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-39 · **Working as:** Individual  
**Presentation video:** VIDEO_LINK

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Miray Sönmezay | 230206012 | @miraysonmezay |

## What the project does

Contact Book is a console program written in Python. It stores contacts with their name,
one or more phone numbers, an e-mail address and groups (for example *Family* or *Friends*)
in a JSON file, so nothing is lost when the program is closed. It is meant for anyone who
wants a simple, offline address book that runs in the terminal.

Features:

- **Add** a contact. E-mail addresses and phone numbers are checked with string methods
  (`strip`, `count`, `split`, `replace`, `isdigit`, ...). Leaving the name empty cancels.
- **List** all contacts.
- **Search by any field**: in all fields at once, or only in name, phone, e-mail or group.
  The search is not case sensitive and also finds part of a word (`ever` finds *Everdeen*).
- **Edit** a contact. Every value is shown in [brackets]; pressing Enter keeps it.
- **Delete** a contact after a confirmation question.
- **Export** all contacts to a **CSV** file (opens in Excel) or to a **vCard** (`.vcf`)
  file that phones and e-mail programs can import. *(vCard export is the optional extension.)*

## How to install and run

**Requirements:** Python 3 (tested with Python 3.13). No external packages are needed;
the project only uses the Python standard library (`json`, `os`, `csv`).

```bash
git clone https://github.com/miraysonmezay/se307-39-contact-book.git
cd se307-39-contact-book
python main.py
```

On macOS and Linux, use `python3` instead of `python`.

> Run the program from the main project folder (`se307-39-contact-book`), because it reads
> and saves the contacts in `data/contacts.json`, relative to that folder.

Use the menu by typing a number and pressing Enter. `0` saves and exits.

### Running the tests

From the main project folder:

```bash
python -m tests.test_validation
python -m tests.test_contacts
python -m tests.test_export
```

Each test file prints a "passed" message when all its checks succeed.

## Example output

Searching for `ever` in all fields:

```
--- Search ---
Where do you want to search?
1. All fields
2. Name
3. Phone
4. E-mail
5. Group
Your choice (press Enter for all fields):
Search for: ever
2 contact(s) found:
[1] Katniss Everdeen
    Phones:     +905550000001
    E-mail:     katniss.everdeen@panem.test
    Groups: Friends
    Birthday: 2000-01-01
[2] Primrose Everdeen
    Phones:     +905550000002
    E-mail:     primrose.everdeen@panem.test
    Groups: Family
    Birthday: 2000-01-02
```

## Data

| Data / file | Source | Licence / terms of use |
|---|---|---|
| `data/contacts.json` | Created by me as test data | – |

> No real people's personal data, passwords or health records are stored. The sample
> contacts use names of fictional characters, e-mail addresses on the reserved `.test`
> domain and placeholder phone numbers.

## Folder structure

```
├── README.md
├── requirements.txt        # no external packages are needed
├── main.py                 # entry point: menu, questions and messages for the user
├── src/
│   ├── storage.py          # load and save the contacts as JSON
│   ├── validation.py       # e-mail and phone checks with string methods
│   ├── contacts.py         # add, search, update and delete contacts
│   └── export.py           # export to CSV and vCard
├── tests/
│   ├── test_validation.py  # tests for e-mail and phone checks
│   ├── test_contacts.py    # tests for adding, searching, updating, deleting
│   └── test_export.py      # tests for CSV and vCard export
├── data/
│   └── contacts.json       # the saved contacts (made-up test data)
└── exports/                # created when exporting; not stored in the repository
```

## Design

The program is split into files with one job each. Only `main.py` talks to the user with
`input` and `print`. The functions in `src/` only work with data, so they can be tested
without typing anything into the menu.

When the program starts, it loads the JSON file into a dictionary and shows the menu in a
loop until the user chooses `0`. All contacts are kept in one dictionary: the key is the
contact ID and the value is another dictionary with the details of that contact.

```json
"3": {
    "name": "Gale Hawthorne",
    "phones": ["+905550000003", "0555 000 00 13"],
    "email": "gale.hawthorne@district12.test",
    "groups": ["Family", "Hunters"],
    "birthday": ""
}
```

A contact can be found directly by its ID, and a dictionary can be saved as JSON without
changing its structure. The IDs are strings because JSON keys are always strings. Phones and
groups are lists because one contact can have several of them.

## Main code decisions

- **New IDs:** `next_id` adds 1 to the biggest existing ID. The IDs are compared as numbers,
  because as text `"10"` is smaller than `"9"`.
- **Validation:** an e-mail address needs exactly one `@`, text on both sides, and a dot inside
  the domain. For phone numbers, spaces, dashes and brackets are removed first; then only
  10–15 digits may be left, with an optional `+` at the start.
- **Search:** the query and the contact are both changed to lower case, and `in` checks if the
  query is part of the text. The user can search in one field or in all of them.
- **Saving:** the file is saved after every add, edit and delete, not only on exit.
- **Editing:** `ask_phones` and `ask_email` have an optional `current` value, so adding and
  editing use the same checks.
- **Deleting:** only `y` or `yes` deletes the contact. Every other answer cancels.
- **CSV export:** columns are separated with `;` because Excel with Turkish settings expects it,
  and the `utf-8-sig` encoding keeps Turkish letters correct.

## Testing

**Automatic tests:** the three test files contain 63 `assert` checks in total.

| File | Checks | What is tested |
|---|---|---|
| `test_validation.py` | 15 | valid and invalid e-mail addresses and phone numbers |
| `test_contacts.py` | 24 | IDs, adding, searching, updating and deleting |
| `test_export.py` | 24 | content of the CSV and vCard files |

**Tests by hand in the menu:**

| Input | Expected and actual result |
|---|---|
| Phone number `12345` | Rejected, the program asks again |
| E-mail `gale@@panem` | Rejected, the program asks again |
| Search for `ever` in all fields | Finds Katniss and Primrose |
| Empty search text | "Search text cannot be empty." |
| Search field `0` | "Invalid choice." |
| Export format `3` | "Invalid choice." |
| Export to CSV, open in Excel | Every value is in its own column |
| Clone into an empty folder and run | The program starts and loads 4 contacts |

**Problems found and fixed:**

- The export test failed because the test read the CSV file with `:` instead of `;`. Printing
  the first row showed that the whole header was in one cell.
- The program first closed without any output, because `main()` was indented and had become
  part of `show_menu()`.
- The edit menu passed `contact` instead of `contacts` to `update_contact`. Nothing would have
  changed, but the program would still have printed "updated". The menu now checks the
  returned `True` or `False`.
- At first there was no way to leave the "Add contact" screen. Now an empty name cancels.

## Limitations

- A birthday cannot be entered or changed in the menu; it can only be written in the JSON file.
- When editing, it is not possible to remove all groups of a contact, because Enter keeps them.
- Phone search depends on how the number was typed: `05550000013` does not find `0555 000 00 13`.
- Excel shows a single phone number as a number (`9.06E+11`). The CSV file itself is correct.
- If the JSON file is damaged, the program stops with an error.
- Finding duplicate contacts and birthday reminders were optional and are not included.

## Who did what

| Member | Contribution | Main files / parts |
|---|---|---|
| Miray Sönmezay (@miraysonmezay) | Whole project: code, tests, README and video | All files |

This is an individual project; every commit was made from my own GitHub account.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance; suggesting the program structure and the code for each step; explaining Python concepts; reviewing my code and finding bugs; writing most comments and docstrings; drafting this README | All files. I typed the program code myself following the suggested code, then ran, tested and debugged it. |
| autopep8 | Formatting the code | `src/contacts.py` |