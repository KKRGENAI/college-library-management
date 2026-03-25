# =============================================================
# FILE: sample_data.py
# PURPOSE: Load pre-made sample data for testing and demonstration
# PROJECT: College Library Management System
# DEVELOPED BY: KKR Gen AI Innovations
# WEBSITE: https://kkrgenaiinnovations.com/
# =============================================================
#
# WHY DO WE NEED SAMPLE DATA?
# ----------------------------
# When you first run the application, the library is empty.
# Manually adding 15 books and 10 students takes a lot of time.
# This file contains ready-made data so you can:
#   ✓ Test all features immediately
#   ✓ See how the system looks with real data
#   ✓ Practice issuing and returning books right away
#
# SAMPLE DATA INCLUDES:
#   → 15 books from various subjects (CSE, Maths, Physics, etc.)
#   → 10 students from different branches and years
# =============================================================

import database as db
from models import Book, Student
from utils import (
    print_header, print_success, print_error, print_info,
    print_warning, confirm_action, press_enter_to_continue, Colors
)


def load_sample_data():
    """
    Loads pre-defined books and students into the library system.
    Called from the main menu when user selects "Load Sample Data".
    """
    print_header("LOAD SAMPLE DATA FOR TESTING")

    # ─────────────────────────────────────────
    # 15 SAMPLE BOOKS
    # Covers: Computer Science, Math, Physics,
    #         Electronics, Mechanical, Data Science, Chemistry, Management
    # ─────────────────────────────────────────
    sample_books = [
        {
            "title":         "Introduction to Python Programming",
            "author":        "Mark Lutz",
            "publisher":     "O'Reilly Media",
            "year":          2023,
            "category":      "Computer Science",
            "total_copies":  5,
            "isbn":          "978-1491919200"
        },
        {
            "title":         "Data Structures and Algorithms",
            "author":        "Thomas H. Cormen",
            "publisher":     "MIT Press",
            "year":          2022,
            "category":      "Computer Science",
            "total_copies":  4,
            "isbn":          "978-0262046305"
        },
        {
            "title":         "Database Management Systems",
            "author":        "Raghu Ramakrishnan",
            "publisher":     "McGraw-Hill Education",
            "year":          2021,
            "category":      "Computer Science",
            "total_copies":  6,
            "isbn":          "978-0072465631"
        },
        {
            "title":         "Engineering Mathematics Vol 1",
            "author":        "H.K. Dass",
            "publisher":     "S. Chand Publishing",
            "year":          2020,
            "category":      "Mathematics",
            "total_copies":  8,
            "isbn":          "978-8121903455"
        },
        {
            "title":         "Engineering Physics",
            "author":        "B.K. Pandey and S. Chaturvedi",
            "publisher":     "CBS Publishers",
            "year":          2022,
            "category":      "Physics",
            "total_copies":  5,
            "isbn":          "978-8123924007"
        },
        {
            "title":         "Digital Electronics and Logic Design",
            "author":        "M. Morris Mano",
            "publisher":     "Pearson Education",
            "year":          2021,
            "category":      "Electronics",
            "total_copies":  4,
            "isbn":          "978-0132774208"
        },
        {
            "title":         "Operating Systems: Three Easy Pieces",
            "author":        "Remzi Arpaci-Dusseau",
            "publisher":     "Arpaci-Dusseau Books",
            "year":          2022,
            "category":      "Computer Science",
            "total_copies":  3,
            "isbn":          "978-1985086593"
        },
        {
            "title":         "Computer Networks",
            "author":        "Andrew S. Tanenbaum",
            "publisher":     "Pearson Education",
            "year":          2021,
            "category":      "Computer Science",
            "total_copies":  4,
            "isbn":          "978-0132126953"
        },
        {
            "title":         "Fluid Mechanics Fundamentals",
            "author":        "Frank M. White",
            "publisher":     "McGraw-Hill Education",
            "year":          2021,
            "category":      "Mechanical Engineering",
            "total_copies":  3,
            "isbn":          "978-0073398273"
        },
        {
            "title":         "Strength of Materials",
            "author":        "R.K. Bansal",
            "publisher":     "Laxmi Publications",
            "year":          2020,
            "category":      "Mechanical Engineering",
            "total_copies":  5,
            "isbn":          "978-8131808146"
        },
        {
            "title":         "Artificial Intelligence: A Modern Approach",
            "author":        "Stuart Russell and Peter Norvig",
            "publisher":     "Pearson Education",
            "year":          2022,
            "category":      "Artificial Intelligence",
            "total_copies":  3,
            "isbn":          "978-0134610993"
        },
        {
            "title":         "Hands-On Machine Learning with Scikit-Learn",
            "author":        "Aurelien Geron",
            "publisher":     "O'Reilly Media",
            "year":          2023,
            "category":      "Data Science",
            "total_copies":  4,
            "isbn":          "978-1492032649"
        },
        {
            "title":         "Linear Algebra and Its Applications",
            "author":        "Gilbert Strang",
            "publisher":     "Cengage Learning",
            "year":          2021,
            "category":      "Mathematics",
            "total_copies":  4,
            "isbn":          "978-1305658004"
        },
        {
            "title":         "Organic Chemistry",
            "author":        "Paula Y. Bruice",
            "publisher":     "Pearson Education",
            "year":          2021,
            "category":      "Chemistry",
            "total_copies":  3,
            "isbn":          "978-0134042282"
        },
        {
            "title":         "Business Communication Today",
            "author":        "Courtland Bovee and John Thill",
            "publisher":     "Pearson Education",
            "year":          2022,
            "category":      "Management",
            "total_copies":  5,
            "isbn":          "978-0137544431"
        },
    ]

    # ─────────────────────────────────────────
    # 10 SAMPLE STUDENTS
    # Mix of branches (CSE, ECE, MECH, CIVIL, IT) and years (1-4)
    # ─────────────────────────────────────────
    sample_students = [
        {"name": "Ravi Kumar Sharma",   "email": "ravi.sharma@college.edu",   "phone": "9876543210", "branch": "CSE",   "year": 2},
        {"name": "Priya Lakshmi Reddy", "email": "priya.reddy@college.edu",   "phone": "9876543211", "branch": "CSE",   "year": 3},
        {"name": "Amit Singh Chauhan",  "email": "amit.singh@college.edu",    "phone": "9876543212", "branch": "ECE",   "year": 1},
        {"name": "Sneha Patel Joshi",   "email": "sneha.patel@college.edu",   "phone": "9876543213", "branch": "MECH",  "year": 3},
        {"name": "Kiran Babu Nair",     "email": "kiran.nair@college.edu",    "phone": "9876543214", "branch": "CIVIL", "year": 2},
        {"name": "Deepika Rao Menon",   "email": "deepika.rao@college.edu",   "phone": "9876543215", "branch": "CSE",   "year": 4},
        {"name": "Suresh Mohan Pillai", "email": "suresh.pillai@college.edu", "phone": "9876543216", "branch": "ECE",   "year": 3},
        {"name": "Ananya Gupta Sharma", "email": "ananya.gupta@college.edu",  "phone": "9876543217", "branch": "CSE",   "year": 1},
        {"name": "Rajesh Verma Kumar",  "email": "rajesh.verma@college.edu",  "phone": "9876543218", "branch": "MECH",  "year": 4},
        {"name": "Kavitha Subramaniam", "email": "kavitha.sub@college.edu",   "phone": "9876543219", "branch": "IT",    "year": 2},
    ]

    # ── Check if data already exists ──
    existing_books    = db.load_all_books()
    existing_students = db.load_all_students()

    if existing_books or existing_students:
        print_warning(
            f"Library already has {len(existing_books)} book(s) and "
            f"{len(existing_students)} student(s)."
        )
        if not confirm_action("Add sample data on top of existing data?"):
            print_info("Sample data loading cancelled.")
            press_enter_to_continue()
            return

    # ── Add sample books ──
    books = existing_books.copy()
    print_info(f"Adding {len(sample_books)} sample books...")
    print()

    for book_data in sample_books:
        book_id = db.get_next_id("book")
        book    = Book(
            book_id=book_id,
            title=book_data["title"],
            author=book_data["author"],
            publisher=book_data["publisher"],
            year=book_data["year"],
            category=book_data["category"],
            total_copies=book_data["total_copies"],
            available_copies=book_data["total_copies"],  # All available initially
            isbn=book_data["isbn"]
        )
        books.append(book)
        print(f"  {Colors.GREEN}+{Colors.RESET} [{book_id}] {book_data['title'][:45]}")

    db.save_all_books(books)

    # ── Add sample students ──
    students = existing_students.copy()
    print()
    print_info(f"Adding {len(sample_students)} sample students...")
    print()

    for student_data in sample_students:
        student_id = db.get_next_id("student")
        student    = Student(
            student_id=student_id,
            name=student_data["name"],
            email=student_data["email"],
            phone=student_data["phone"],
            branch=student_data["branch"],
            year=student_data["year"]
        )
        students.append(student)
        print(f"  {Colors.GREEN}+{Colors.RESET} [{student_id}] {student_data['name']} "
              f"({student_data['branch']} - Year {student_data['year']})")

    db.save_all_students(students)

    # ── Success message ──
    print()
    print_success(
        f"Sample data loaded! "
        f"{len(sample_books)} books and {len(sample_students)} students added."
    )
    print_info("You can now test all features. Try issuing a book to a student!")
    print()
    print(f"  {Colors.CYAN}Quick Start Guide:{Colors.RESET}")
    print(f"  1. Go to Issue/Return → Issue Book")
    print(f"  2. Enter Student ID: STU001  (Ravi Kumar Sharma)")
    print(f"  3. Enter Book ID: BK001  (Introduction to Python Programming)")
    print(f"  4. Confirm and see the transaction created!")
    print()

    press_enter_to_continue()
