# 📒 Contact Management System

## 📌 Project Description

The Contact Management System is a Python-based command-line application that allows users to store, manage, and organize contact details efficiently. It uses dictionaries for data storage and provides complete CRUD (Create, Read, Update, Delete) operations along with search and export functionality.

---

## 🎯 Objectives

* To understand and implement Python dictionaries
* To build modular programs using functions
* To perform file handling using JSON
* To implement input validation and error handling
* To create a real-world usable application

---

## ✨ Features

* ✅ Add new contacts with validation
* 🔍 Search contacts (supports partial matching)
* ✏️ Update existing contact details
* 🗑️ Delete contacts with confirmation
* 📋 View all contacts in formatted output
* 💾 Save and load contacts using JSON
* 📤 Export contacts to CSV
* 📊 View contact statistics
* ⚠️ Error handling and input validation

---

## 🛠️ Technologies Used

* Python
* JSON (for data storage)
* CSV (for exporting data)
* Regular Expressions (for validation)

---

## 📁 Project Structure

```
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── test_contacts.py
│── README.md
│── requirements.txt
└── .gitignore
```

---

## ▶️ How to Run

1. Clone or download the project
2. Open the folder in terminal or VS Code
3. Run the program:

```
python contacts_manager.py
```

4. Follow the on-screen menu

---

## 🧠 Data Structure

```
contacts = {
    "John Doe": {
        "phone": "1234567890",
        "email": "john@example.com"
    }
}
```

---

## 📊 Sample Menu

```
==== CONTACT MANAGER ====
1. Add
2. Search
3. Update
4. Delete
5. View All
6. Export CSV
7. Stats
8. Exit
```

---

## 📸 Sample Output

```
Enter name: Rahul
Enter phone: 9876543210
Enter email: rahul@gmail.com

✅ Contact added!

Rahul → 9876543210 (rahul@gmail.com)
```

---

## ⚠️ Challenges & Solutions

**Challenge:** Handling duplicate contact names
**Solution:** Prevented duplicates and provided update option

**Challenge:** Validating phone numbers
**Solution:** Used regular expressions to clean and verify input

**Challenge:** Searching efficiently
**Solution:** Implemented case-insensitive partial matching

**Challenge:** Data persistence
**Solution:** Used JSON file handling for saving and loading data

---

## 🧪 Testing

Basic test cases are included in:

```
test_contacts.py
```

Run using:

```
python test_contacts.py
```

---

## 🚀 Future Enhancements

* GUI version using Tkinter
* Contact grouping and filtering
* Password protection system
* Backup and restore functionality

---

## 🙌 Conclusion

This project demonstrates how Python can be used to build a practical and efficient contact management system. It strengthens core programming concepts and provides hands-on experience with real-world problem solving.
