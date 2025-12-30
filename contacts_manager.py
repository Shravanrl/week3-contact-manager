
# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
from datetime import datetime
import csv

DATA_FILE = "contacts_data.json"

def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def load_from_file():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("No existing contacts file found. Starting fresh.")
        return {}

def save_to_file(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)
    print("Contacts saved successfully.")

def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Enter phone number: ")
    valid, cleaned = validate_phone(phone)
    if not valid:
        print("Invalid phone number.")
        return

    email = input("Enter email (optional): ").strip()
    if email and not validate_email(email):
        print("Invalid email.")
        return

    contacts[name] = {
        "phone": cleaned,
        "email": email,
        "created_at": datetime.now().isoformat()
    }
    save_to_file(contacts)

def search_contact(contacts):
    term = input("Enter name to search: ").lower()
    for name, info in contacts.items():
        if term in name.lower():
            print(name, info)

def delete_contact(contacts):
    name = input("Enter contact name to delete: ")
    if name in contacts:
        del contacts[name]
        save_to_file(contacts)
        print("Contact deleted.")
    else:
        print("Contact not found.")

def display_all(contacts):
    if not contacts:
        print("No contacts available.")
    for name, info in contacts.items():
        print(name, info)

def main_menu():
    contacts = load_from_file()
    while True:
        print("\n1. Add Contact\n2. Search Contact\n3. Delete Contact\n4. View All\n5. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            display_all(contacts)
        elif choice == "5":
            save_to_file(contacts)
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()
