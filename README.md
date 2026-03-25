# 📚 College Library Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20Mac-lightgrey?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

**A beginner-friendly, fully functional College Library Management System built with Python.**
*No external libraries required — runs out of the box with standard Python!*

---

### Developed by [KKR Gen AI Innovations](https://kkrgenaiinnovations.com/) — *Empowering Tomorrow*

[![Website](https://img.shields.io/badge/Website-kkrgenaiinnovations.com-blue?style=flat-square)](https://kkrgenaiinnovations.com/)
[![Twitter](https://img.shields.io/badge/Twitter-@kkr__genai__-1DA1F2?style=flat-square&logo=twitter)](https://x.com/kkr_genai_)
[![Facebook](https://img.shields.io/badge/Facebook-kkrgenaiinnovations-1877F2?style=flat-square&logo=facebook)](https://www.facebook.com/kkrgenaiinnovations)
[![Instagram](https://img.shields.io/badge/Instagram-@kkrgenaiinnovations-E4405F?style=flat-square&logo=instagram)](https://www.instagram.com/kkrgenaiinnovations/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-KKR%20GenAI%20Innovations-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/company/kkr-genai-innovations/)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-+1%20470--861--6312-25D366?style=flat-square&logo=whatsapp)](https://wa.me/14708616312)

</div>

---

## 📖 Table of Contents

1. [Project Overview](#-project-overview)
2. [Features](#-features)
3. [Project Structure](#-project-structure)
4. [Requirements](#-requirements)
5. [Installation & Setup](#-installation--setup)
6. [How to Run](#-how-to-run)
7. [Step-by-Step Usage Guide](#-step-by-step-usage-guide)
8. [Sample Output Screenshots](#-sample-output-examples)
9. [How the Data is Stored](#-how-the-data-is-stored)
10. [Fine Calculation Logic](#-fine-calculation-logic)
11. [File Descriptions](#-file-descriptions)
12. [Learning Concepts](#-python-concepts-you-will-learn)
13. [About KKR Gen AI Innovations](#-about-kkr-gen-ai-innovations)

---

## 🎯 Project Overview

This is a **Console-Based College Library Management System** built entirely in Python.

It helps a college library manage:
- 📕 Book inventory (add, search, update, delete books)
- 🎓 Student records (register, update, delete students)
- 🔄 Book issue and return process
- 💰 Late fine calculation (Rs. 5/day after due date)
- 📊 Various reports and statistics

> **Who is this for?**
> Students learning Python who want to build a **real-world project** that uses file storage, OOP (classes), menus, and data validation.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📗 **Add Books** | Add new books with title, author, publisher, copies, ISBN |
| 🔍 **Search Books** | Search by Book ID, title, author, or category |
| ✏️ **Update Books** | Modify any book detail |
| 🗑️ **Delete Books** | Remove books (safe — checks if any copies are issued) |
| 👤 **Register Students** | Add students with ID, branch, year, contact info |
| 📤 **Issue Books** | Issue books to students with automatic due date |
| 📥 **Return Books** | Process returns with automatic fine calculation |
| 💰 **Fine System** | Rs. 5/day fine for late returns |
| 📊 **6 Reports** | Overdue books, available books, student history, statistics |
| 💾 **Data Storage** | All data saved in JSON files (no database needed) |
| 🎨 **Colored Output** | Beautiful, color-coded terminal interface |
| 🧪 **Sample Data** | One-click sample data loader for testing |

---

## 📁 Project Structure

```
college-library-management/
│
├── main.py              ← START HERE — Main menu and application entry point
├── library.py           ← Core operations: Book CRUD, Student CRUD, Issue/Return
├── models.py            ← Data models: Book, Student, Transaction classes
├── database.py          ← JSON file storage: load, save, find records
├── reports.py           ← Reports: overdue, available books, statistics
├── sample_data.py       ← Pre-made data for testing (15 books, 10 students)
├── requirements.txt     ← Dependencies (none! — standard Python only)
├── README.md            ← This file
│
└── data/                ← Auto-created when you run the app
    ├── books.json           ← All book records
    ├── students.json        ← All student records
    ├── transactions.json    ← All issue/return records
    └── counters.json        ← Auto-increment ID counters
```

> **Note:** The `data/` folder is created automatically when you run `python main.py` for the first time.

---

## ✅ Requirements

- **Python 3.7 or higher** (No other packages needed!)

To check your Python version:
```bash
python --version
```
or
```bash
python3 --version
```

**Expected output:**
```
Python 3.11.0
```

---

## 🔧 Installation & Setup

### Step 1 — Check Python is Installed

```bash
python --version
```

If you see `Python 3.7+`, you're ready. If not, download Python from [python.org](https://www.python.org/downloads/)

---

### Step 2 — Download / Clone the Project

**Option A: Clone from GitHub**
```bash
git clone https://github.com/KKRGENAI/college-library-management.git
```

**Option B: Download ZIP**
Click the green **Code** button on GitHub → **Download ZIP** → Extract the folder

---

### Step 3 — Navigate to the Project Folder

```bash
cd college-library-management
```

**On Windows, it might look like:**
```cmd
cd C:\Users\YourName\Downloads\college-library-management
```

---

### Step 4 — Verify All Files Are Present

```bash
# On Windows
dir

# On Linux/Mac
ls -la
```

**You should see:**
```
main.py
library.py
models.py
database.py
reports.py
sample_data.py
requirements.txt
README.md
```

---

## ▶️ How to Run

```bash
python main.py
```

On some systems:
```bash
python3 main.py
```

**That's it!** The application will:
1. Create the `data/` folder automatically
2. Show the main menu

---

## 📘 Step-by-Step Usage Guide

### 🚀 Quick Start (Recommended for First Run)

**Step 1:** Run the application
```bash
python main.py
```

**Step 2:** Load sample data (to avoid typing everything manually)
```
Enter your choice: 5
```
Type `yes` when asked to confirm. This adds 15 books and 10 students.

**Step 3:** Try issuing a book
```
Enter your choice: 3   ← Issue / Return Book
Enter your choice: 1   ← Issue Book
Enter Student ID: STU001
Enter Book ID: BK001
```

**Step 4:** View reports
```
Enter your choice: 4   ← Reports
Enter your choice: 6   ← Library Statistics
```

---

### 📗 Feature 1: Add a New Book

From the main menu:
```
Enter your choice: 1    ← Book Management
Enter your choice: 1    ← Add New Book
```

**Input:**
```
Enter Book Title                           : Clean Code
Enter Author Name                          : Robert C. Martin
Enter Publisher Name                       : Prentice Hall
Enter Publication Year (e.g., 2023)        : 2008
Enter Category (e.g., CSE / Math / Physics): Computer Science
Enter Number of Copies                     : 3
Enter ISBN (optional - press Enter to skip): 978-0132350884
```

**Output:**
```
  ✓ Book 'Clean Code' added successfully!

  Book ID assigned: BK016
  Copies available: 3
```

---

### 🎓 Feature 2: Register a Student

```
Enter your choice: 2    ← Student Management
Enter your choice: 1    ← Register New Student
```

**Input:**
```
Enter Student Full Name           : Arjun Mehta
Enter Email Address               : arjun.mehta@college.edu
Enter Phone Number (10 digits)    : 9988776655
Enter Branch (e.g., CSE/ECE/MECH) : CSE
Enter Academic Year (1-4)         : 2
```

**Output:**
```
  ✓ Student 'Arjun Mehta' registered successfully!

  Student ID assigned: STU011
```

---

### 📤 Feature 3: Issue a Book

```
Enter your choice: 3    ← Issue / Return Book
Enter your choice: 1    ← Issue Book
```

**Input:**
```
Enter Student ID (e.g., STU001): STU011
Enter Book ID to issue (e.g., BK001): BK016
```

**Output:**
```
  ✓ Student: Arjun Mehta | CSE - Year 2 | Books currently issued: 0

  ✓ Book: Clean Code | Author: Robert C. Martin | Available: 3

  ────────────────────────────────────────────────────────
    ISSUE CONFIRMATION
  ────────────────────────────────────────────────────────
  Student    : Arjun Mehta (STU011)
  Book       : Clean Code (BK016)
  Issue Date : 25-Mar-2026
  Due Date   : 08-Apr-2026 (14 days)
  Fine Rate  : Rs. 5.0/day after due date
  ────────────────────────────────────────────────────────

  Confirm issue? (yes/no): yes

  ✓ Book issued successfully!
  Transaction ID : TXN001
  Due Date       : 08-Apr-2026

  ℹ Remind student to return book by the due date to avoid fines.
```

---

### 📥 Feature 4: Return a Book

```
Enter your choice: 3    ← Issue / Return Book
Enter your choice: 2    ← Return Book
```

**Input (returned on time):**
```
Enter Transaction ID (e.g., TXN001): TXN001
```

**Output (on-time return):**
```
  ───────────────────────────────────────────────────────
    RETURN SUMMARY
  ───────────────────────────────────────────────────────
  Transaction : TXN001
  Student     : Arjun Mehta
  Book        : Clean Code
  Issue Date  : 25-Mar-2026
  Due Date    : 08-Apr-2026
  Return Date : 05-Apr-2026

    Returned on time! No fine charged.
  ───────────────────────────────────────────────────────

  Confirm return? (yes/no): yes

  ✓ Book returned successfully!
```

**Output (late return — 3 days overdue):**
```
  ───────────────────────────────────────────────────────
    RETURN SUMMARY
  ───────────────────────────────────────────────────────
  Transaction : TXN001
  Student     : Arjun Mehta
  Book        : Clean Code
  Issue Date  : 25-Mar-2026
  Due Date    : 08-Apr-2026
  Return Date : 11-Apr-2026

    LATE RETURN: 3 day(s) overdue!
  Fine Rate   : Rs. 5.00 per day
    TOTAL FINE  : Rs. 15.00
  ───────────────────────────────────────────────────────

  ⚠ Collect fine of Rs. 15.00 from the student.
```

---

### 🔍 Feature 5: Search Books

```
Enter your choice: 1    ← Book Management
Enter your choice: 3    ← Search Books
```

**Input:**
```
  Search by:
  1. Book ID
  2. Title (partial match allowed)
  3. Author
  4. Category

  Enter choice (1-4): 2
  Enter Title to search: python
```

**Output:**
```
  ✓ Found 1 book(s) matching 'python':

+--------+-------------------------------+------------------+-----------------+------+-----------+
| Book ID| Title                         | Author           | Category        | Year | Available |
+--------+-------------------------------+------------------+-----------------+------+-----------+
| BK001  | Introduction to Python Prog...| Mark Lutz        | Computer Science| 2023 | 5         |
+--------+-------------------------------+------------------+-----------------+------+-----------+
  Total: 1 record(s)
```

---

### 📊 Feature 6: Library Statistics Dashboard

```
Enter your choice: 4    ← Reports & Statistics
Enter your choice: 6    ← Library Statistics Dashboard
```

**Output:**
```
════════════════════════════════════════════════════════════
                 LIBRARY STATISTICS DASHBOARD
════════════════════════════════════════════════════════════

  ────────────────────────────────────────────────────
    BOOKS
  ────────────────────────────────────────────────────
  Total Unique Titles      : 15
  Total Physical Copies    : 61
  Available for Issue      : 54
  Currently Issued         : 7

    STUDENTS
  ────────────────────────────────────────────────────
  Total Registered         : 10
  Students with Books      : 4

    TRANSACTIONS
  ────────────────────────────────────────────────────
  Total Transactions       : 7
  Currently Issued         : 7
  Total Returned           : 0
  Overdue (not returned)   : 0
  Total Fines Collected    : Rs. 0.00

    BOOKS BY CATEGORY
  ────────────────────────────────────────────────────
  Computer Science       : ████████ (5)
  Mathematics            : ████ (2)
  Mechanical Engineering : ████ (2)
  Physics                : ██ (1)
  Electronics            : ██ (1)
  Artificial Intelligence: ██ (1)
  Data Science           : ██ (1)
  Chemistry              : ██ (1)
  Management             : ██ (1)
```

---

### ⚠️ Feature 7: Overdue Books Report

```
Enter your choice: 4    ← Reports
Enter your choice: 3    ← Overdue Books & Pending Fines
```

**Output:**
```
════════════════════════════════════════════════════════════
              REPORT: OVERDUE BOOKS & PENDING FINES
════════════════════════════════════════════════════════════

+--------+--------------------+--------------------+-----------+-----------+-----------+
| TXN ID | Student Name       | Book Title         | Due Date  | Days Late | Fine (Rs.)|
+--------+--------------------+--------------------+-----------+-----------+-----------+
| TXN002 | Priya Lakshmi R... | Data Structures... | 01-Mar-26 | 24 days   | Rs. 120.00|
| TXN005 | Suresh Mohan Pi... | Computer Networks  | 05-Mar-26 | 20 days   | Rs. 100.00|
+--------+--------------------+--------------------+-----------+-----------+-----------+
  Total: 2 record(s)

    Total Pending Fines: Rs. 220.00
```

---

### 👁️ Feature 8: View All Books

```
Enter your choice: 1    ← Book Management
Enter your choice: 2    ← View All Books
```

**Output:**
```
════════════════════════════════════════════════════════════
                   ALL BOOKS IN LIBRARY
════════════════════════════════════════════════════════════

+-------+------------------------+--------------------+------------------+------+-------+-----------+
|Book ID| Title                  | Author             | Category         | Year | Total | Available |
+-------+------------------------+--------------------+------------------+------+-------+-----------+
| BK001 | Introduction to Pyt... | Mark Lutz          | Computer Science | 2023 | 5     | 5         |
| BK002 | Data Structures and... | Thomas H. Cormen   | Computer Science | 2022 | 4     | 4         |
| BK003 | Database Management... | Raghu Ramakrishnan | Computer Science | 2021 | 6     | 6         |
| BK004 | Engineering Mathema... | H.K. Dass          | Mathematics      | 2020 | 8     | 8         |
| BK005 | Engineering Physics    | B.K. Pandey and ...| Physics          | 2022 | 5     | 5         |
+-------+------------------------+--------------------+------------------+------+-------+-----------+
  Total: 15 record(s)
```

---

## 💾 How the Data is Stored

All data is saved in the `data/` folder as human-readable **JSON files**.

### books.json (example entry):
```json
{
    "book_id": "BK001",
    "title": "Introduction to Python Programming",
    "author": "Mark Lutz",
    "publisher": "O'Reilly Media",
    "year": 2023,
    "category": "Computer Science",
    "total_copies": 5,
    "available_copies": 4,
    "isbn": "978-1491919200"
}
```

### students.json (example entry):
```json
{
    "student_id": "STU001",
    "name": "Ravi Kumar Sharma",
    "email": "ravi.sharma@college.edu",
    "phone": "9876543210",
    "branch": "CSE",
    "year": 2,
    "books_issued": ["TXN001"]
}
```

### transactions.json (example entry):
```json
{
    "transaction_id": "TXN001",
    "book_id": "BK001",
    "student_id": "STU001",
    "issue_date": "2026-03-25",
    "due_date": "2026-04-08",
    "return_date": null,
    "fine_amount": 0.0,
    "status": "ISSUED"
}
```

> You can open these files in any text editor (Notepad, VS Code) to see your data!

---

## 💰 Fine Calculation Logic

| Scenario | Calculation | Example |
|----------|-------------|---------|
| Returned on or before due date | **Fine = Rs. 0** | Issued: 01-Apr, Due: 15-Apr, Returned: 14-Apr → **Rs. 0** |
| Returned after due date | **Fine = Days Late × Rs. 5** | Due: 15-Apr, Returned: 18-Apr → 3 days × Rs. 5 = **Rs. 15** |
| Not yet returned (overdue) | **Fine accumulates daily** | Due: 01-Mar, Today: 25-Mar → 24 days × Rs. 5 = **Rs. 120** |

**Settings (configurable in `library.py`):**
```python
ISSUE_DAYS          = 14    # Days before due date
FINE_PER_DAY        = 5.0   # Rs. 5 per day after due date
MAX_BOOKS_PER_STUDENT = 3   # Max books per student
```

---

## 📄 File Descriptions

| File | Purpose | Key Functions |
|------|---------|---------------|
| `main.py` | Entry point, all menus | `main_menu()`, `book_management_menu()`, `student_management_menu()` |
| `library.py` | All CRUD operations | `add_book()`, `register_student()`, `issue_book()`, `return_book()` |
| `models.py` | Data classes | `Book`, `Student`, `Transaction` |
| `database.py` | JSON file read/write | `load_all_books()`, `save_all_books()`, `get_next_id()` |
| `reports.py` | Reports & stats | `report_overdue_books()`, `show_library_statistics()` |
| `sample_data.py` | Test data loader | `load_sample_data()` |
| `utils.py` | Helper functions | `print_table()`, `get_input()`, `format_date()` |

---

## 🧠 Python Concepts You Will Learn

By studying this project, you will understand:

| Concept | Where Used |
|---------|-----------|
| **Classes & Objects (OOP)** | `models.py` — `Book`, `Student`, `Transaction` classes |
| **@dataclass decorator** | `models.py` — cleaner class definitions |
| **@classmethod** | `models.py` — `from_dict()` methods |
| **File I/O (JSON)** | `database.py` — reading and writing data files |
| **Loops (while/for)** | `main.py` — menu loops; `library.py` — searching records |
| **Functions** | Every file — breaking code into small, reusable pieces |
| **Exception Handling (try/except)** | `database.py` — safe file reading |
| **List comprehensions** | Multiple files — filtering records |
| **String formatting (f-strings)** | `utils.py` — colorful output |
| **Datetime operations** | `models.py` — due date, overdue calculation |
| **Type hints** | All files — `def function(param: str) -> bool:` |
| **Module imports** | `main.py` — imports from other `.py` files |
| **os module** | `utils.py` — clear screen; `database.py` — folder/file creation |

---

## 🗺️ Learning Roadmap

If you're new to Python, study the files in this order:

```
1. models.py       → Understand data structures (classes)
2. utils.py        → See how helper functions work
3. database.py     → Learn file storage with JSON
4. library.py      → Core business logic (the main operations)
5. reports.py      → Data analysis and display
6. sample_data.py  → How to populate test data
7. main.py         → How everything connects together
```

---

## ❓ Common Issues & Solutions

| Problem | Solution |
|---------|----------|
| `python: command not found` | Use `python3 main.py` instead |
| Colors not showing (Windows) | Run in Windows Terminal (not old cmd.exe) |
| `ModuleNotFoundError` | Make sure you are in the correct folder (`cd college-library-management`) |
| Data not saving | Make sure the `data/` folder exists or let the app create it |
| Book/Student not found | IDs are case-insensitive — try `BK001` or `bk001` |

---

## 🔮 Suggested Improvements (for Advanced Students)

After mastering this project, try adding:

- [ ] **Password protection** for the librarian
- [ ] **Email notifications** when books are overdue (using `smtplib`)
- [ ] **Export reports to CSV** (using `csv` module)
- [ ] **GUI interface** using `tkinter`
- [ ] **Real database** using `sqlite3` (built-in Python module)
- [ ] **Reservation system** — let students reserve a book that's currently issued
- [ ] **Multiple copies tracking** — track which specific copy (e.g., Copy #2) is issued

---

## 🏢 About KKR Gen AI Innovations

<div align="center">

**KKR Gen AI Innovations** is a leading global IT solutions provider committed to revolutionizing the way businesses operate through innovative design, cutting-edge technology, and intelligent, data-driven solutions.

> *"Future-proofing businesses with AI-powered solutions, cutting-edge digital technologies, and transformative training programs."*

</div>

### 🛠️ Services Offered
- 🤖 AI Solutions & Machine Learning
- 📊 Data Analytics
- 💻 Software Development
- 📱 App & Web Development
- ☁️ Cloud Management
- 🔍 SEO Optimization
- 🎨 Design & Development
- 📣 Digital Marketing

### 🎓 Training Programs
- Corporate AI Training (IT Professionals)
- AI Training for Non-IT Professionals
- Kids AI Learning Programs
- Python & Data Science Bootcamps

### 📞 Contact Us

| Channel | Details |
|---------|---------|
| 🌐 Website | [kkrgenaiinnovations.com](https://kkrgenaiinnovations.com/) |
| 📧 Email | info@kkrgenaiinnovations.com |
| 📧 Support | support@kkrgenaiinnovations.com |
| 📞 Phone | +91 6300591685 |
| 💬 WhatsApp | [+1 470-861-6312](https://wa.me/14708616312) |
| 🐦 Twitter | [@kkr_genai_](https://x.com/kkr_genai_) |
| 📘 Facebook | [kkrgenaiinnovations](https://www.facebook.com/kkrgenaiinnovations) |
| 📸 Instagram | [@kkrgenaiinnovations](https://www.instagram.com/kkrgenaiinnovations/) |
| 💼 LinkedIn | [KKR GenAI Innovations](https://www.linkedin.com/company/kkr-genai-innovations/) |

### 📍 Address
6-35 Ijjupeta Village, Laveru Mandal,
Srikakulam District, Andhra Pradesh — 532168, India

---

## 📃 License

This project is licensed under the **MIT License** — free to use, modify, and distribute for educational purposes.

---

<div align="center">

**Made with ❤️ by [KKR Gen AI Innovations](https://kkrgenaiinnovations.com/)**

*Empowering Tomorrow — One Student at a Time*

⭐ **If this project helped you learn Python, give it a star on GitHub!** ⭐

</div>
