"""
FutureTech Real-World Python Simulation #004
Python Contact Management System
"""

contacts = [
    {"id": "C001", "name": "Anita", "phone": "9876543210",
     "email": "anita@example.com", "city": "Chennai"},
    {"id": "C002", "name": "Rahul", "phone": "9876501234",
     "email": "rahul@example.com", "city": "Bangalore"},
    {"id": "C003", "name": "Priya", "phone": "9876545678",
     "email": "priya@example.com", "city": "Coimbatore"},
]


def display_contact(contact):
    print(
        f'ID: {contact["id"]} | Name: {contact["name"]} | '
        f'Phone: {contact["phone"]} | Email: {contact["email"]} | '
        f'City: {contact["city"]}'
    )


def contact_id_exists(contact_id):
    return any(c["id"].lower() == contact_id.lower() for c in contacts)


def find_contact_by_id(contact_id):
    for contact in contacts:
        if contact["id"].lower() == contact_id.lower():
            return contact
    return None


def validate_name(name):
    return bool(name.strip())


def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10


def validate_email(email):
    return "@" in email and "." in email.split("@")[-1]


def add_contact():
    print("\n========== ADD CONTACT ==========")
    contact_id = input("Contact ID: ").strip()

    if not contact_id:
        print("Contact ID is required.")
        return
    if contact_id_exists(contact_id):
        print("Contact ID already exists.")
        return

    name = input("Name: ").strip()
    if not validate_name(name):
        print("Name is required.")
        return

    phone = input("Phone (10 digits): ").strip()
    if not validate_phone(phone):
        print("Phone number must contain exactly 10 digits.")
        return

    email = input("Email: ").strip().lower()
    if not validate_email(email):
        print("Enter a valid email address.")
        return

    city = input("City: ").strip()
    if not city:
        print("City is required.")
        return

    contacts.append({
        "id": contact_id,
        "name": name,
        "phone": phone,
        "email": email,
        "city": city,
    })
    print("Contact added successfully.")


def view_contacts():
    print("\n========== CONTACT LIST ==========")
    if not contacts:
        print("No contacts available.")
        return
    for contact in contacts:
        display_contact(contact)


def search_contacts():
    print("\n========== SEARCH CONTACT ==========")
    keyword = input("Search by ID, name, phone, email or city: ").strip().lower()

    if not keyword:
        print("Search value is required.")
        return

    results = [
        c for c in contacts
        if keyword in c["id"].lower()
        or keyword in c["name"].lower()
        or keyword in c["phone"]
        or keyword in c["email"].lower()
        or keyword in c["city"].lower()
    ]

    if not results:
        print("No contacts found.")
        return

    print(f"\n{len(results)} contact(s) found.")
    for contact in results:
        display_contact(contact)


def update_contact():
    print("\n========== UPDATE CONTACT ==========")
    contact_id = input("Contact ID to update: ").strip()
    contact = find_contact_by_id(contact_id)

    if contact is None:
        print("Contact not found.")
        return

    print("Press Enter to keep the current value.")
    name = input(f'Name [{contact["name"]}]: ').strip()
    phone = input(f'Phone [{contact["phone"]}]: ').strip()
    email = input(f'Email [{contact["email"]}]: ').strip().lower()
    city = input(f'City [{contact["city"]}]: ').strip()

    if name:
        if not validate_name(name):
            print("Invalid name.")
            return
        contact["name"] = name

    if phone:
        if not validate_phone(phone):
            print("Phone number must contain exactly 10 digits.")
            return
        contact["phone"] = phone

    if email:
        if not validate_email(email):
            print("Enter a valid email address.")
            return
        contact["email"] = email

    if city:
        contact["city"] = city

    print("Contact updated successfully.")


def delete_contact():
    print("\n========== DELETE CONTACT ==========")
    contact_id = input("Contact ID to delete: ").strip()
    contact = find_contact_by_id(contact_id)

    if contact is None:
        print("Contact not found.")
        return

    confirmation = input(
        f'Delete {contact["name"]} ({contact["id"]})? (y/n): '
    ).strip().lower()

    if confirmation == "y":
        contacts.remove(contact)
        print("Contact deleted successfully.")
    else:
        print("Delete operation cancelled.")


def contact_summary():
    print("\n========== CONTACT SUMMARY ==========")
    if not contacts:
        print("No contacts available.")
        return

    cities = {}
    for contact in contacts:
        city = contact["city"]
        cities[city] = cities.get(city, 0) + 1

    print(f"Total Contacts: {len(contacts)}")
    print(f"Cities: {len(cities)}")
    print("\nContacts by City:")
    for city, count in sorted(cities.items()):
        print(f"- {city}: {count}")


def show_menu():
    print("\n" + "=" * 50)
    print("       PYTHON CONTACT MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Contact Summary")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contacts()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            contact_summary()
        elif choice == "7":
            print("Thank you for using the Contact Management System.")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
