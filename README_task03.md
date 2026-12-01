# Contact Book

A simple menu-driven command-line contact book written in Python. Contacts are saved in a JSON file, so they are still there the next time you run the program.

Created as **Task 03** of the Python Programming Internship at **UpStartInterns**.

## Features

- **Add** a contact (name and phone number)
- **List** all contacts in a numbered table
- **Search** contacts by part of a name (not case-sensitive, e.g. `nid` finds `Nido Shah`)
- **Edit** a contact (press Enter to keep the current value)
- **Delete** a contact (asks for confirmation first)
- **Saves automatically** to `contacts.json` after every add, edit and delete
- **Starts with an empty contact book** if `contacts.json` is missing or broken

## Requirements

- Python 3.x
- Only the standard library `json` module is used. Nothing to install.

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python task03_contact_book.py
```

(On some systems use `python3` or `py` instead of `python`.)

4. Choose an option from the menu by typing its number.

`contacts.json` is created automatically in the folder where you run the script, after you add your first contact.

## Menu

```
========== CONTACT BOOK ==========
1. Add contact
2. List contacts
3. Search contacts
4. Edit contact
5. Delete contact
6. Exit
==================================
```

## Example

```
No.  Name                  Phone
---------------------------------------------
1    Nido Shah             +91 98200 12345
2    Riya Patel            022-2345678
```

Saved in `contacts.json` like this:

```json
[
    {
        "name": "Nido Shah",
        "phone": "+91 98200 12345"
    },
    {
        "name": "Riya Patel",
        "phone": "022-2345678"
    }
]
```

## Edge Cases Handled

| Situation | Behaviour |
|-----------|-----------|
| `contacts.json` missing | Starts with an empty contact book |
| `contacts.json` broken or in the wrong format | Starts with an empty contact book |
| Empty name | Contact is not added |
| Invalid phone number (e.g. `abc`) | Contact is not added or changed |
| Empty search text | Asks the user to type something |
| No search match | Shows "No matching contacts found." |
| Edit/delete with a wrong or non-number choice | Shows a message and returns to the menu |
| Invalid menu choice | Shows a message and shows the menu again |

## Decisions Made

- Each contact has a **name** and a **phone number** only, because the brief does not ask for more.
- **Duplicate names are allowed**, since two different people can share a name. Edit and delete use the contact's number from the list.
- A phone number may contain digits, spaces, `+`, `-` and brackets, and must have at least one digit.
- If the JSON file is broken, the program starts empty. The broken file is replaced the next time a contact is saved.

## Functions

| Function | Purpose |
|----------|---------|
| `load_contacts()` | Reads contacts from the JSON file (empty list if missing or broken) |
| `save_contacts(contacts)` | Writes contacts to the JSON file |
| `add_contact(contacts)` | Adds a new contact |
| `list_contacts(contacts)` | Shows all contacts |
| `search_contacts(contacts)` | Finds contacts by part of a name |
| `edit_contact(contacts)` | Changes a contact's name and/or phone |
| `delete_contact(contacts)` | Removes a contact after confirmation |
| `is_valid_phone(phone)` | Checks the phone number |
| `is_valid_data(data)` | Checks that loaded JSON has the right shape |
| `print_contacts(contacts)` | Prints a numbered table |
| `get_contact_number(contacts)` | Asks which contact to edit or delete |
| `show_menu()` / `main()` | Menu display and main loop |

## Author

Nido, Python Programming Intern, UpStartInterns
