# Contact Book with Search
 
**Course:** SE307 Programming with Python · Fall 2026–27
**Topic code:** SE307-39 · **Working as:** Individual
 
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
├── exports/                # created when exporting; not stored in the repository
└── reports/
    └── final_report.pdf    # final report
```
 
## Who did what
 
| Member | Main responsibilities | Main files / parts |
|---|---|---|
| @miraysonmezay | Design, all code, tests, report and video | All files |
 
This is an individual project; every commit was made from my own GitHub account.
 
## External code, libraries and AI tools
 
| What | Used for | Where |
|---|---|---|
| Python standard library: `json`, `os`, `csv` | Saving and loading contacts, file paths, CSV export | `src/storage.py`, `src/export.py`, `main.py` |
| Claude (AI assistant by Anthropic) | Step-by-step guidance through the project; explaining Python concepts; suggesting the program structure and code for each step; reviewing my code and helping me find bugs; a first draft of this README | All files. I typed every file myself, ran and tested it, fixed the bugs and can explain every part. |
 
## Reports and video
 
- Final report: [`reports/final_report.pdf`](reports/final_report.pdf)
- Presentation video: *link will be added at the final submission*
 