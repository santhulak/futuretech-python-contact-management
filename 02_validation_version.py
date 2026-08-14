"""Day 4 - Validation Version."""

contacts = []


def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10


def is_valid_email(email):
    return "@" in email and "." in email.split("@")[-1]


def contact_id_exists(contact_id):
    return any(c["id"].lower() == contact_id.lower() for c in contacts)


def add_contact():
    contact_id = input("Contact ID: ").strip()
    if not contact_id:
        print("Contact ID is required.")
        return
    if contact_id_exists(contact_id):
        print("Contact ID already exists.")
        return

    name = input("Name: ").strip()
    if not name:
        print("Name is required.")
        return

    phone = input("Phone (10 digits): ").strip()
    if not is_valid_phone(phone):
        print("Phone number must contain exactly 10 digits.")
        return

    email = input("Email: ").strip().lower()
    if not is_valid_email(email):
        print("Enter a valid email address.")
        return

    city = input("City: ").strip()
    if not city:
        print("City is required.")
        return

    contacts.append({
        "id": contact_id, "name": name, "phone": phone,
        "email": email, "city": city
    })
    print("Contact added successfully.")


def main():
    while True:
        print("\n1. Add Contact\n2. View Contacts\n3. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            for c in contacts:
                print(c)
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
