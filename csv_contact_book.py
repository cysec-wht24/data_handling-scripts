"""
 Challenge: CLI Contact Book (CSV-Powered)

Create a terminal-based contact book tool that stores and manages contacts using a CSV file.

Your program should:
1. Ask the user to choose one of the following options:
   - Add a new contact
   - View all contacts
   - Search for a contact by name
   - Exit
2. Store contacts in a file called `contacts.csv` with columns:
   - Name
   - Phone
   - Email
3. If the file doesn't exist, create it automatically.
4. Keep the interface clean and clear.

Example:
Add Contact
View All Contacts
Search Contact
Exit

Bonus:
- Format the contact list in a table-like view
- Allow partial match search
- Prevent duplicate names from being added
"""

import csv
import os

FILENAME = "contacts.csv"

if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email"])

def add_contact():
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    #check for duplicates
    with open(FILENAME, 'r', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
           if row["Name"].lower() == name.lower():
               print("Contact name already exists")
               return
    
    with open(FILENAME, 'a', newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, phone, email])
        print("Contact added")


def view_contacts():
    with open(FILENAME, 'r', encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)

        if len(rows) < 1:
            print("No contacts found")
            return
        
        print("\n Your contacts: \n")

        for row in rows[1:]:
            print(f"{row[0]} | {row[1]} | {row[2]}")
        print()

def search_contact():
    term = input("Enter the name to search: ").strip().lower()
    found = False

    with open(FILENAME, 'r', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if term in row["Name"].lower():
                print(f"{row["Name"]} | {row["Phone"]}")
                found = True

    if not found:
        print("No matching contact found")

def update_contact():
    term = input("Enter the name to update: ").strip().lower()
    new_contact_no = input("Enter the new number: ").strip()

    with open(FILENAME, 'r', newline="", encoding="utf-8") as f:
        read = csv.DictReader(f)
        rows = list(read) # read and store

    for row in rows:
        if row["Name"].lower() == term:
            row["Phone"] = new_contact_no # update in memory

    with open(FILENAME, 'w', newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow()
    
    print("Contact updated if it was present")

def delete_contact():
    term = input("Enter the name to delete: ").strip().lower()

    with open(FILENAME, 'r', newline="", encoding="utf-8") as f:
        rows = csv.reader(f)

    with open(FILENAME, 'w', newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for row in rows:
            if row["Name"] != term:
                writer.writerow(row)

    print(f"{term} contact removed if it was present")


def main():

    while True:
        print("\n📒 Contact Book")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option (1-4)").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Thanks for using our software")
            break
        else:
            print("Invalid choice of number")

if __name__ == "__main__":
    main()


'''whats the difference between reader and dictreader simillarly writer and dictwriter
why do we pass the encoding argument with the open method - for consistency
Windows - cp1252
Mac/Linux - utf-8

JSON is a data format, so Python provides json.dump(python_object, file)
because it can serialize (convert) an entire object at once.

CSV is a tabular format.
It does NOT support nested objects, key–value hierarchy, or complex structures.
So Python makes you write data row by row using csv.writer / csv.DictWriter.

| Mode   | What it does  | Can read? | Can write? | Deletes existing data? |
| ------ | ------------- | --------- | ---------- | ---------------------- |
| `"r"`  | Read only     | ✅         | ❌          | ❌                      |
| `"w"`  | Write only    | ❌         | ✅          | ✅ (immediately)        |
| `"a"`  | Append        | ❌         | ✅          | ❌                      |
| `"r+"` | Read & Write  | ✅         | ✅          | ❌                      |
| `"w+"` | Write & Read  | ✅         | ✅          | ✅                      |
| `"a+"` | Append & Read | ✅         | ✅          | ❌                      |

JSON object  ↔  Python dict
JSON array   ↔  Python list

# READ
json.load(f) - "r"

# WRITE
json.dump(data, f) - "w"

# MODIFY
data["key"] = value or data.append({"name": "New User"})
Need to read completely then modify then dump unlike CSV
'''