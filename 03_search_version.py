"""Day 4 - Search and Filtering Version."""

contacts = [
    {"id": "C001", "name": "Anita", "phone": "9876543210",
     "email": "anita@example.com", "city": "Chennai"},
    {"id": "C002", "name": "Rahul", "phone": "9876501234",
     "email": "rahul@example.com", "city": "Bangalore"},
    {"id": "C003", "name": "Priya", "phone": "9876545678",
     "email": "priya@example.com", "city": "Coimbatore"},
]


def search_contacts(keyword):
    keyword = keyword.strip().lower()
    return [
        c for c in contacts
        if keyword in c["id"].lower()
        or keyword in c["name"].lower()
        or keyword in c["phone"]
        or keyword in c["email"].lower()
        or keyword in c["city"].lower()
    ]


def main():
    while True:
        keyword = input("\nSearch ID/name/phone/email/city (or 'exit'): ").strip()
        if keyword.lower() == "exit":
            break
        results = search_contacts(keyword)
        if results:
            for c in results:
                print(c)
        else:
            print("No contacts found.")


if __name__ == "__main__":
    main()
