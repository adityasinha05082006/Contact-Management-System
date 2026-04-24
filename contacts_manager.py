import json
import re
import csv
from datetime import datetime

FILE_NAME = "contacts_data.json"

# ---------------- VALIDATION ----------------
def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

# ---------------- FILE HANDLING ----------------
def load_contacts():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)

# ---------------- ADD ----------------
def add_contact(contacts):
    name = input("Enter name: ").strip()

    if name in contacts:
        print("⚠️ Contact already exists!")
        return

    while True:
        phone = input("Enter phone: ")
        valid, phone = validate_phone(phone)
        if valid:
            break
        print("Invalid phone!")

    email = input("Enter email: ")
    if email and not validate_email(email):
        print("Invalid email!")
        email = ""

    contacts[name] = {
        "phone": phone,
        "email": email,
        "created": datetime.now().isoformat()
    }

    print("✅ Contact added!")

# ---------------- SEARCH ----------------
def search_contact(contacts):
    term = input("Enter name to search: ").lower()
    found = False

    for name, info in contacts.items():
        if term in name.lower():
            print(f"\n{name} → {info['phone']} ({info['email']})")
            found = True

    if not found:
        print("❌ No contact found")

# ---------------- UPDATE ----------------
def update_contact(contacts):
    name = input("Enter name to update: ")

    if name not in contacts:
        print("❌ Not found")
        return

    phone = input("New phone: ")
    valid, phone = validate_phone(phone)

    if valid:
        contacts[name]["phone"] = phone

    email = input("New email: ")
    if validate_email(email):
        contacts[name]["email"] = email

    print("✅ Updated!")

# ---------------- DELETE ----------------
def delete_contact(contacts):
    name = input("Enter name to delete: ")

    if name in contacts:
        confirm = input("Are you sure? (y/n): ")
        if confirm == 'y':
            del contacts[name]
            print("🗑️ Deleted!")
    else:
        print("❌ Not found")

# ---------------- DISPLAY ----------------
def display_all(contacts):
    if not contacts:
        print("No contacts available")
        return

    print("\n📒 CONTACT LIST")
    for name, info in contacts.items():
        print(f"{name} → {info['phone']} ({info['email']})")

# ---------------- EXPORT ----------------
def export_csv(contacts):
    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email"])

        for name, info in contacts.items():
            writer.writerow([name, info['phone'], info['email']])

    print("📤 Exported to CSV!")

# ---------------- STATS ----------------
def stats(contacts):
    print(f"\nTotal Contacts: {len(contacts)}")

# ---------------- MENU ----------------
def menu():
    contacts = load_contacts()

    while True:
        print("\n==== CONTACT MANAGER ====")
        print("1. Add")
        print("2. Search")
        print("3. Update")
        print("4. Delete")
        print("5. View All")
        print("6. Export CSV")
        print("7. Stats")
        print("8. Exit")

        choice = input("Choose: ")

        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            search_contact(contacts)
        elif choice == '3':
            update_contact(contacts)
        elif choice == '4':
            delete_contact(contacts)
        elif choice == '5':
            display_all(contacts)
        elif choice == '6':
            export_csv(contacts)
        elif choice == '7':
            stats(contacts)
        elif choice == '8':
            save_contacts(contacts)
            print("💾 Saved & Exit")
            break
        else:
            print("Invalid choice!")

# ---------------- RUN ----------------
if __name__ == "__main__":
    menu()