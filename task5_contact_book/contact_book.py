# Contact Book
# Author: Prince Ramina
# CodSoft Python Internship - Task 5

import json
import os

SAVE_FILE = "my_contacts.json"

def load_all():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    return []

def save_all(contacts):
    with open(SAVE_FILE, "w") as f:
        json.dump(contacts, f, indent=2)

def show_list(contacts):
    if not contacts:
        print("\n  No contacts yet. Add someone!")
        return
    print(f"\n  {'#':<4} {'Name':<20} {'Phone':<15}")
    print("  " + "-" * 40)
    for i, c in enumerate(contacts, 1):
        print(f"  {i:<4} {c['name']:<20} {c['phone']:<15}")
    print("  " + "-" * 40)

def add_contact(contacts):
    print("\n  -- New Contact --")
    name    = input("  Name    : ").strip()
    phone   = input("  Phone   : ").strip()
    email   = input("  Email   : ").strip()
    address = input("  Address : ").strip()

    if not name or not phone:
        print("  Name and phone number are required.")
        return

    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    save_all(contacts)
    print(f"  '{name}' saved to your contact book!")

def search_contact(contacts):
    keyword = input("\n  Search (name or phone): ").strip().lower()
    found = [c for c in contacts if keyword in c["name"].lower() or keyword in c["phone"]]

    if not found:
        print("  No matches found.")
        return

    print(f"\n  Found {len(found)} contact(s):")
    for c in found:
        print(f"\n    Name    : {c['name']}")
        print(f"    Phone   : {c['phone']}")
        print(f"    Email   : {c['email']}")
        print(f"    Address : {c['address']}")

def update_contact(contacts):
    show_list(contacts)
    if not contacts:
        return
    try:
        pick = int(input("  Enter contact number to update: "))
        if not (1 <= pick <= len(contacts)):
            print("  Invalid number.")
            return
    except ValueError:
        print("  Enter a valid number.")
        return

    c = contacts[pick - 1]
    print(f"\n  Editing '{c['name']}' — press Enter to keep current value\n")

    new_name    = input(f"  Name    [{c['name']}]: ").strip()
    new_phone   = input(f"  Phone   [{c['phone']}]: ").strip()
    new_email   = input(f"  Email   [{c['email']}]: ").strip()
    new_address = input(f"  Address [{c['address']}]: ").strip()

    if new_name:    c["name"] = new_name
    if new_phone:   c["phone"] = new_phone
    if new_email:   c["email"] = new_email
    if new_address: c["address"] = new_address

    save_all(contacts)
    print("  Contact updated successfully!")

def delete_contact(contacts):
    show_list(contacts)
    if not contacts:
        return
    try:
        pick = int(input("  Enter contact number to delete: "))
        if not (1 <= pick <= len(contacts)):
            print("  Invalid number.")
            return
    except ValueError:
        print("  Enter a valid number.")
        return

    confirm = input(f"  Delete '{contacts[pick-1]['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        removed = contacts.pop(pick - 1)
        save_all(contacts)
        print(f"  '{removed['name']}' has been deleted.")
    else:
        print("  Cancelled.")

def main():
    contacts = load_all()
    print("=============================")
    print("   Prince Ramina's Contact Book  ")
    print("=============================")

    actions = {
        "1": ("View All Contacts",   lambda: show_list(contacts)),
        "2": ("Add New Contact",     lambda: add_contact(contacts)),
        "3": ("Search Contact",      lambda: search_contact(contacts)),
        "4": ("Update Contact",      lambda: update_contact(contacts)),
        "5": ("Delete Contact",      lambda: delete_contact(contacts)),
    }

    while True:
        print("\n  What would you like to do?")
        for key, (label, _) in actions.items():
            print(f"  {key}. {label}")
        print("  6. Exit")

        choice = input("\n>> ").strip()

        if choice == "6":
            print("  Goodbye! Your contacts are saved.")
            break
        elif choice in actions:
            actions[choice][1]()
        else:
            print("  That's not a valid option.")

if __name__ == "__main__":
    main()
