"""Day 4 - Basic Version: lists, dictionaries, functions and CRUD."""

contacts = []


def add_contact():
    contact = {
        "id": input("Contact ID: ").strip(),
        "name": input("Name: ").strip(),
        "phone": input("Phone: ").strip(),
        "email": input("Email: ").strip(),
        "city": input("City: ").strip(),
    }
    contacts.append(contact)
    print("Contact added successfully.")


def view_contacts():
    if not contacts:
        print("No contacts available.")
        return
    for c in contacts:
        print(c)


def search_contact():
    keyword = input("Search by name or ID: ").strip().lower()
    results = [c for c in contacts
               if keyword in c["name"].lower() or keyword in c["id"].lower()]
    if results:
        for c in results:
            print(c)
    else:
        print("No contacts found.")


def delete_contact():
    contact_id = input("Contact ID to delete: ").strip().lower()
    for c in contacts:
        if c["id"].lower() == contact_id:
            contacts.remove(c)
            print("Contact deleted successfully.")
            return
    print("Contact not found.")


def main():
    while True:
        print("\n1. Add Contact\n2. View Contacts\n3. Search Contact\n4. Delete Contact\n5. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
