# 📇 Python Contact Management System

## 🚀 FutureTech Real-World Python Simulation #004

> **Don't Just Learn Python. Simulate the Job.**

A practical beginner-friendly Python project that simulates a real workplace requirement: building a contact management application for a small business, HR team, sales team, or support department.

## 🎯 Project Objectives

Build an application that can:

- Add contacts
- View contacts
- Search by ID, name, phone, email, or city
- Update contacts
- Delete contacts
- Validate input
- Prevent duplicate contact IDs
- Generate a contact summary
- Analyze contacts by city
- Run basic automated tests

## 🧠 Python Concepts

| Concept | Application |
|---|---|
| Lists | Store multiple contacts |
| Dictionaries | Represent contact records |
| Functions | Organize features |
| Loops | Menu and record processing |
| Conditions | Validation and decisions |
| List comprehension | Search/filter |
| CRUD | Add, view, update, delete |
| String methods | Case-insensitive search |
| Validation | Phone, email, required fields |
| Aggregation | City-wise counts |
| unittest | Automated validation tests |

## 🛠️ Technology

- Python 3
- VS Code
- Jupyter / Google Colab for experimentation
- GitHub
- Python `unittest`

**No third-party packages are required.**

## 📂 Project Structure

```text
futuretech-python-contact-management/
├── README.md
├── contact_manager.py
├── 01_basic_version.py
├── 02_validation_version.py
├── 03_search_version.py
├── test_contact_manager.py
├── sample_contacts.csv
├── requirements.txt
└── .gitignore
```

## 📄 Files

### `contact_manager.py`
Complete final CLI application with Add, View, Search, Update, Delete, Summary, validation, and duplicate-ID prevention.

### `01_basic_version.py`
Beginner version focusing on lists, dictionaries, functions, loops, and basic CRUD.

### `02_validation_version.py`
Adds required-field, phone, email, and duplicate-ID validation.

### `03_search_version.py`
Focuses on multi-field search and filtering.

### `test_contact_manager.py`
Basic automated tests using Python's built-in `unittest`.

### `sample_contacts.csv`
Sample data for a future CSV-storage enhancement.

## ▶️ How to Run

### 1. Check Python

```bash
python --version
```

or:

```bash
python3 --version
```

### 2. Clone the repository

```bash
git clone https://github.com/santhulak/futuretech-python-contact-management.git
cd futuretech-python-contact-management
```

### 3. Run the final project

```bash
python contact_manager.py
```

## 🖥️ Application Menu

```text
==================================================
       PYTHON CONTACT MANAGEMENT SYSTEM
==================================================
1. Add Contact
2. View Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Contact Summary
7. Exit

Enter your choice:
```

## 🗃️ Contact Data Model

Each contact is represented by a dictionary:

```python
contact = {
    "id": "C001",
    "name": "Anita",
    "phone": "9876543210",
    "email": "anita@example.com",
    "city": "Chennai"
}
```

Multiple contacts are stored in a list.

## 1️⃣ Add Contact

Example:

```text
Contact ID: C004
Name: Meena
Phone (10 digits): 9988776655
Email: meena@example.com
City: Madurai
```

Expected:

```text
Contact added successfully.
```

## 2️⃣ View Contacts

Displays all current contact records.

## 3️⃣ Search Contact

Search using:

- Contact ID
- Name
- Phone
- Email
- City

The search is case-insensitive.

## 4️⃣ Update Contact

Enter an existing Contact ID. Press Enter to retain the current value.

Example:

```text
Contact ID to update: C001
Name [Anita]:
Phone [9876543210]: 9876543211
Email [anita@example.com]:
City [Chennai]:
```

## 5️⃣ Delete Contact

The application asks for confirmation before deleting a record.

## 6️⃣ Contact Summary

Displays:

- Total contacts
- Number of cities
- Contacts by city

## 🛡️ Input Validation

Examples:

```text
Name:
→ Name is required.

Phone: abc123
→ Phone number must contain exactly 10 digits.

Email: anitaexample.com
→ Enter a valid email address.

Contact ID: C001
→ Contact ID already exists.
```

## 🔎 Search Logic

The final project demonstrates multi-field filtering:

```python
results = [
    contact
    for contact in contacts
    if keyword in contact["id"].lower()
    or keyword in contact["name"].lower()
    or keyword in contact["phone"]
    or keyword in contact["email"].lower()
    or keyword in contact["city"].lower()
]
```

## 🧪 Testing Checklist

| Test | Expected Result |
|---|---|
| Add valid contact | Contact added |
| Duplicate ID | Rejected |
| Empty name | Rejected |
| Invalid phone | Rejected |
| Invalid email | Rejected |
| Search existing contact | Matching contact shown |
| Search missing contact | No contacts found |
| Update contact | Record changed |
| Delete contact | Record removed |
| Empty contact list | Graceful message |

## 🧪 Run Automated Tests

```bash
python -m unittest test_contact_manager.py
```

Expected result:

```text
.......
----------------------------------------------------------------------
Ran 7 tests

OK
```

## 🧠 Developer + Tester Thinking

Ask:

```text
What if the user enters empty data?
What if the Contact ID already exists?
What if the contact doesn't exist?
What if the phone is invalid?
What if the email is invalid?
What if the search returns no results?
What happens after deleting a contact?
Does the summary update correctly?
```

The objective is to move beyond “the code runs” toward **real software quality thinking**.

## 🚀 Future Enhancements

### Level 1 — CSV Storage
Store contacts in `contacts.csv`.

### Level 2 — JSON Storage
Store contacts in `contacts.json`.

### Level 3 — SQLite
Move the contact list into a database.

### Level 4 — Categories
Add Family, Friend, Client, Colleague, Business, Other.

### Level 5 — Favorites
Add a favorite flag and a favorites view.

### Level 6 — Streamlit Dashboard
Create a browser-based dashboard with search, forms, tables, and charts.

### Level 7 — Automated Testing
Add tests for add, search, update, delete, validation, and duplicate IDs.

## 🎯 Extension Tasks

1. Add Date of Birth.
2. Add Contact Category.
3. Add Favorites.
4. Export contacts to CSV.
5. Move records to SQLite.
6. Build a Streamlit dashboard.
7. Add more automated tests.

## 💼 Portfolio Description

> **Python Contact Management System** — Developed a menu-driven Python application for managing contact records with CRUD operations, multi-field search and filtering, input validation, duplicate ID prevention, contact summaries, and unit tests.

## 🔗 Project Resources

**Blog Tutorial:**  
https://futuretech-simulation.com/blog/b/python-contact-management-system-project

**GitHub Repository:**  
https://github.com/santhulak/futuretech-python-contact-management

## 📚 FutureTech Real-World Python Simulation Series

| # | Project | Status |
|---|---|---|
| #001 | Student Performance Analyzer | ✅ Completed |
| #002 | Python Expense Tracker | ✅ Completed |
| #003 | Employee Salary Analyzer | ✅ Completed |
| #004 | Contact Management System | 🚀 Current |
| #005 | Coming Soon | 🔜 |

## 🌟 FutureTech Simulation Method

```text
🎯 Requirement
      ↓
🧠 Analyze
      ↓
🏗️ Design
      ↓
🐍 Code
      ↓
🧪 Test
      ↓
🐞 Debug
      ↓
🚀 Improve
      ↓
💻 GitHub
      ↓
📁 Portfolio
```

## 👩‍💻 FutureTech Simulation Academy

### Don't Just Learn Technology. Simulate the Job.

**Learn → Simulate → Build → Test → Improve → Share**

## 📜 License

Educational and learning purposes. You may use, modify, and extend this project for learning and portfolio development.
