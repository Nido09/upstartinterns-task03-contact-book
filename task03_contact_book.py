"""
Task 03 - Contact Book
UpStartInterns - Python Programming Internship

A menu-driven contact book that can add, list, search, edit and delete
contacts. Contacts are saved in a JSON file, so they are still there
the next time you run the program.
"""

import json

FILENAME = "contacts.json"


def is_valid_phone(phone):
    """A phone number may contain digits, spaces, + - ( ) and at least one digit."""
    allowed = "0123456789+-() "
    has_digit = False
    for character in phone:
        if character not in allowed:
            return False
        if character.isdigit():
            has_digit = True
    return has_digit


def is_valid_data(data):
    """Check that loaded data is a list of dictionaries with text 'name' and 'phone'."""
    if not isinstance(data, list):
        return False
    for item in data:
        if not isinstance(item, dict):
            return False
        if not isinstance(item.get("name"), str):
            return False
        if not isinstance(item.get("phone"), str):
            return False
    return True


def load_contacts():
    """Load contacts from the JSON file. Return an empty list if missing or broken."""
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError):
        # OSError  -> file is missing or cannot be opened
        # ValueError -> file contains broken JSON
        return []

    if is_valid_data(data):
        return data
    return []  # JSON was readable but not in the shape we expect


def save_contacts(contacts):
    """Write all contacts to the JSON file."""
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=4)
    except OSError:
        print("Warning: could not save contacts to the file.")


def print_contacts(contacts):
    """Print contacts as a numbered table."""
    print(f"{'No.':<5}{'Name':<22}{'Phone'}")
    print("-" * 45)
    for number, contact in enumerate(contacts, start=1):
        print(f"{number:<5}{contact['name']:<22}{contact['phone']}")


def get_contact_number(contacts):
    """Show all contacts and ask which one to use. Return its list position, or None."""
    if len(contacts) == 0:
        print("No contacts yet.")
        return None

    print_contacts(contacts)
    number_text = input("Enter the contact number: ").strip()
    try:
        number = int(number_text)
    except ValueError:
        print("Invalid input. Please enter a number from the list.")
        return None

    if 1 <= number <= len(contacts):
        return number - 1  # lists start at 0, our table starts at 1
    print("No contact with that number.")
    return None


def add_contact(contacts):
    """Ask for a name and phone number, then add the contact."""
    name = input("Enter name: ").strip()
    if name == "":
        print("Name cannot be empty. Contact not added.")
        return

    phone = input("Enter phone number: ").strip()
    if not is_valid_phone(phone):
        print("Invalid phone number. Use digits (spaces, +, -, ( ) are allowed).")
        return

    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print(f"Contact '{name}' added.")


def list_contacts(contacts):
    """Show all contacts."""
    if len(contacts) == 0:
        print("No contacts yet.")
        return
    print_contacts(contacts)


def search_contacts(contacts):
    """Find contacts whose name contains the text typed by the user."""
    text = input("Enter part of a name to search: ").strip().lower()
    if text == "":
        print("Search text cannot be empty.")
        return

    matches = []
    for contact in contacts:
        if text in contact["name"].lower():
            matches.append(contact)

    if len(matches) == 0:
        print("No matching contacts found.")
    else:
        print(f"{len(matches)} match(es) found:")
        print_contacts(matches)


def edit_contact(contacts):
    """Change the name and/or phone number of an existing contact."""
    index = get_contact_number(contacts)
    if index is None:
        return

    contact = contacts[index]
    print("Press Enter to keep the current value.")
    new_name = input(f"New name [{contact['name']}]: ").strip()
    new_phone = input(f"New phone [{contact['phone']}]: ").strip()

    if new_phone != "" and not is_valid_phone(new_phone):
        print("Invalid phone number. Nothing was changed.")
        return

    if new_name != "":
        contact["name"] = new_name
    if new_phone != "":
        contact["phone"] = new_phone

    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts):
    """Delete a contact after asking for confirmation."""
    index = get_contact_number(contacts)
    if index is None:
        return

    name = contacts[index]["name"]
    answer = input(f"Delete '{name}'? (y/n): ").strip().lower()
    if answer == "y":
        contacts.pop(index)
        save_contacts(contacts)
        print(f"Contact '{name}' deleted.")
    else:
        print("Delete cancelled.")


def show_menu():
    print()
    print("========== CONTACT BOOK ==========")
    print("1. Add contact")
    print("2. List contacts")
    print("3. Search contacts")
    print("4. Edit contact")
    print("5. Delete contact")
    print("6. Exit")
    print("==================================")


def main():
    contacts = load_contacts()
    print(f"Loaded {len(contacts)} contact(s) from '{FILENAME}'.")

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()
        print()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
