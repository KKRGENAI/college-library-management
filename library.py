# =============================================================
# FILE: library.py
# PURPOSE: Core library operations - Books, Students, Issue, Return
# PROJECT: College Library Management System
# DEVELOPED BY: KKR Gen AI Innovations
# WEBSITE: https://kkrgenaiinnovations.com/
# =============================================================
#
# This file contains ALL the main operations of our library:
#   1. Book Management   → Add, View, Search, Update, Delete books
#   2. Student Management→ Register, View, Search, Update, Delete students
#   3. Issue/Return      → Issue book to student, Return book, Calculate fine
#
# HOW IT WORKS:
#   - Each function handles one specific task (one responsibility)
#   - We load data from JSON → do the operation → save back to JSON
#   - We always validate input before doing anything
# =============================================================

from datetime import datetime, timedelta
from typing import List

import database as db
from models import Book, Student, Transaction
from utils import (
    print_header, print_success, print_error, print_warning,
    print_info, print_table, get_input, get_int_input,
    confirm_action, format_date, press_enter_to_continue, Colors
)


# ─────────────────────────────────────────────────────────────
# LIBRARY SETTINGS / RULES
# ─────────────────────────────────────────────────────────────
ISSUE_DAYS          = 14     # Books can be borrowed for 14 days
FINE_PER_DAY        = 5.0    # Fine: Rs. 5 per day after due date
MAX_BOOKS_PER_STUDENT = 3    # Max 3 books per student at a time


# =============================================================
#  SECTION 1: BOOK MANAGEMENT
# =============================================================

def add_book():
    """
    Adds a new book to the library.

    Steps:
        1. Ask librarian for book details
        2. Generate a unique Book ID automatically
        3. Create a Book object
        4. Save to books.json

    Sample Input/Output:
        Enter Book Title       : Introduction to Python
        Enter Author Name      : Mark Lutz
        Enter Publisher Name   : O'Reilly Media
        Enter Publication Year : 2023
        Enter Category         : Computer Science
        Enter Number of Copies : 5
        ✓ Book added with ID: BK001
    """
    print_header("ADD NEW BOOK")

    # ── Collect book information from user ──
    title     = get_input("Enter Book Title                          : ")
    author    = get_input("Enter Author Name                         : ")
    publisher = get_input("Enter Publisher Name                      : ")
    year      = get_int_input("Enter Publication Year (e.g., 2023)       : ",
                              min_val=1800, max_val=2030)
    category  = get_input("Enter Category (e.g., CSE / Math / Physics): ")
    copies    = get_int_input("Enter Number of Copies                    : ",
                              min_val=1, max_val=500)
    isbn      = get_input("Enter ISBN (optional - press Enter to skip): ", required=False)

    # ── Generate unique ID and create Book object ──
    book_id  = db.get_next_id("book")
    new_book = Book(
        book_id=book_id,
        title=title,
        author=author,
        publisher=publisher,
        year=year,
        category=category,
        total_copies=copies,
        available_copies=copies,   # Initially all copies are available
        isbn=isbn
    )

    # ── Load existing books, add new one, save back ──
    books = db.load_all_books()
    books.append(new_book)

    if db.save_all_books(books):
        print_success(f"Book '{title}' added successfully!")
        print(f"\n  {Colors.CYAN}Book ID assigned: {Colors.BOLD}{book_id}{Colors.RESET}")
        print(f"  Copies available: {copies}")
    else:
        print_error("Failed to save book. Please try again.")

    press_enter_to_continue()


def view_all_books():
    """
    Displays ALL books in the library as a formatted table.

    Shows: Book ID, Title, Author, Category, Year, Total Copies, Available Copies
    """
    print_header("ALL BOOKS IN LIBRARY")

    books = db.load_all_books()

    if not books:
        print_warning("No books in library yet. Use 'Add New Book' or load sample data.")
        press_enter_to_continue()
        return

    headers = ["Book ID", "Title", "Author", "Category", "Year", "Total", "Available"]
    rows = []
    for b in books:
        rows.append([
            b.book_id,
            b.title[:22],
            b.author[:18],
            b.category[:15],
            b.year,
            b.total_copies,
            b.available_copies
        ])

    print_table(headers, rows)
    press_enter_to_continue()


def search_books():
    """
    Searches for books by different criteria.

    Search options:
        1. By Book ID  (e.g., search "BK003")
        2. By Title    (e.g., search "python")
        3. By Author   (e.g., search "lutz")
        4. By Category (e.g., search "mathematics")

    Note: Search is case-insensitive and finds partial matches.
    """
    print_header("SEARCH BOOKS")

    print(f"  {Colors.BOLD}Search by:{Colors.RESET}")
    print(f"  {Colors.CYAN}1.{Colors.RESET} Book ID")
    print(f"  {Colors.CYAN}2.{Colors.RESET} Title (partial match allowed)")
    print(f"  {Colors.CYAN}3.{Colors.RESET} Author")
    print(f"  {Colors.CYAN}4.{Colors.RESET} Category")

    choice  = get_int_input("\n  Enter choice (1-4): ", min_val=1, max_val=4)
    labels  = {1: "Book ID", 2: "Title", 3: "Author", 4: "Category"}
    keyword = get_input(f"  Enter {labels[choice]} to search: ")

    books   = db.load_all_books()
    results = []

    # Search based on user's choice
    for book in books:
        if   choice == 1 and keyword.upper()   in book.book_id.upper():
            results.append(book)
        elif choice == 2 and keyword.lower()   in book.title.lower():
            results.append(book)
        elif choice == 3 and keyword.lower()   in book.author.lower():
            results.append(book)
        elif choice == 4 and keyword.lower()   in book.category.lower():
            results.append(book)

    if not results:
        print_warning(f"No books found matching '{keyword}'.")
    else:
        print_success(f"Found {len(results)} book(s) matching '{keyword}':")
        headers = ["Book ID", "Title", "Author", "Category", "Year", "Available"]
        rows    = [[b.book_id, b.title[:22], b.author[:18],
                    b.category[:15], b.year, b.available_copies]
                   for b in results]
        print_table(headers, rows)

    press_enter_to_continue()


def update_book():
    """
    Updates details of an existing book.

    - User enters Book ID
    - Current details are shown
    - User enters new values (or presses Enter to keep existing value)

    Example:
        Book ID      : BK001
        Current Title: Introduction to Python
        New Title    : (press Enter)       ← keeps "Introduction to Python"
        New Author   : Mark Lutz (Updated) ← updates author name
    """
    print_header("UPDATE BOOK DETAILS")

    book_id = get_input("Enter Book ID to update (e.g., BK001): ")
    book    = db.find_book_by_id(book_id)

    if not book:
        print_error(f"Book ID '{book_id}' not found in library.")
        press_enter_to_continue()
        return

    # Show current details
    print(f"\n  {Colors.BOLD}Current Details:{Colors.RESET}")
    print(f"  Title     : {book.title}")
    print(f"  Author    : {book.author}")
    print(f"  Publisher : {book.publisher}")
    print(f"  Year      : {book.year}")
    print(f"  Category  : {book.category}")
    print(f"\n  {Colors.YELLOW}Press Enter to keep current value.{Colors.RESET}\n")

    # Get new values (empty = keep current)
    new_title     = get_input(f"New Title     [{book.title}]: ",     required=False) or book.title
    new_author    = get_input(f"New Author    [{book.author}]: ",    required=False) or book.author
    new_publisher = get_input(f"New Publisher [{book.publisher}]: ", required=False) or book.publisher
    new_year_str  = input(f"{Colors.CYAN}  New Year     [{book.year}]: {Colors.RESET}").strip()
    new_year      = int(new_year_str) if new_year_str.isdigit() else book.year
    new_category  = get_input(f"New Category  [{book.category}]: ",  required=False) or book.category

    # Update the book in the list
    books = db.load_all_books()
    for i, b in enumerate(books):
        if b.book_id == book.book_id:
            books[i].title     = new_title
            books[i].author    = new_author
            books[i].publisher = new_publisher
            books[i].year      = new_year
            books[i].category  = new_category
            break

    if db.save_all_books(books):
        print_success(f"Book '{book_id}' updated successfully!")
    else:
        print_error("Failed to update book.")

    press_enter_to_continue()


def delete_book():
    """
    Deletes a book permanently from the library.

    SAFETY CHECKS before deletion:
        ✓ Book ID must exist
        ✓ Cannot delete if any copies are currently issued to students
        ✓ Asks for confirmation before deleting
    """
    print_header("DELETE BOOK")

    book_id = get_input("Enter Book ID to delete (e.g., BK001): ")
    book    = db.find_book_by_id(book_id)

    if not book:
        print_error(f"Book ID '{book_id}' not found.")
        press_enter_to_continue()
        return

    print(f"\n  Book: {book}")

    # Safety: Cannot delete if copies are issued
    issued_count = book.total_copies - book.available_copies
    if issued_count > 0:
        print_warning(f"Cannot delete! {issued_count} copy/copies are currently issued to students.")
        print_info("Return all copies first, then try deleting.")
        press_enter_to_continue()
        return

    # Confirm deletion
    if not confirm_action(f"Permanently delete '{book.title}'?"):
        print_info("Delete cancelled.")
        press_enter_to_continue()
        return

    # Remove the book from list
    books = db.load_all_books()
    books = [b for b in books if b.book_id != book.book_id]

    if db.save_all_books(books):
        print_success(f"Book '{book.title}' deleted from library!")
    else:
        print_error("Failed to delete book.")

    press_enter_to_continue()


# =============================================================
#  SECTION 2: STUDENT MANAGEMENT
# =============================================================

def register_student():
    """
    Registers a new student in the library system.

    Steps:
        1. Ask for student's personal details
        2. Generate a unique Student ID
        3. Create Student object
        4. Save to students.json

    Sample:
        Enter Full Name : Ravi Kumar Sharma
        Enter Email     : ravi.sharma@college.edu
        ✓ Student registered with ID: STU001
    """
    print_header("REGISTER NEW STUDENT")

    name   = get_input("Enter Student Full Name           : ")
    email  = get_input("Enter Email Address               : ")
    phone  = get_input("Enter Phone Number (10 digits)    : ")
    branch = get_input("Enter Branch (e.g., CSE/ECE/MECH) : ")
    year   = get_int_input("Enter Academic Year (1-4)          : ", min_val=1, max_val=4)

    student_id  = db.get_next_id("student")
    new_student = Student(
        student_id=student_id,
        name=name,
        email=email,
        phone=phone,
        branch=branch,
        year=year
    )

    students = db.load_all_students()
    students.append(new_student)

    if db.save_all_students(students):
        print_success(f"Student '{name}' registered successfully!")
        print(f"\n  {Colors.CYAN}Student ID assigned: {Colors.BOLD}{student_id}{Colors.RESET}")
    else:
        print_error("Failed to register student.")

    press_enter_to_continue()


def view_all_students():
    """Displays all registered students in a formatted table"""
    print_header("ALL REGISTERED STUDENTS")

    students = db.load_all_students()

    if not students:
        print_warning("No students registered yet.")
        press_enter_to_continue()
        return

    headers = ["Student ID", "Name", "Email", "Phone", "Branch", "Year", "Books Out"]
    rows    = [[s.student_id, s.name[:20], s.email[:22], s.phone,
                s.branch, s.year, len(s.books_issued)]
               for s in students]

    print_table(headers, rows)
    press_enter_to_continue()


def search_students():
    """Searches students by ID, Name, or Branch"""
    print_header("SEARCH STUDENTS")

    print(f"  {Colors.BOLD}Search by:{Colors.RESET}")
    print(f"  {Colors.CYAN}1.{Colors.RESET} Student ID")
    print(f"  {Colors.CYAN}2.{Colors.RESET} Name")
    print(f"  {Colors.CYAN}3.{Colors.RESET} Branch")

    choice  = get_int_input("\n  Enter choice (1-3): ", min_val=1, max_val=3)
    labels  = {1: "Student ID", 2: "Name", 3: "Branch"}
    keyword = get_input(f"  Enter {labels[choice]}: ")

    students = db.load_all_students()
    results  = []

    for s in students:
        if   choice == 1 and keyword.upper() in s.student_id.upper():
            results.append(s)
        elif choice == 2 and keyword.lower() in s.name.lower():
            results.append(s)
        elif choice == 3 and keyword.lower() in s.branch.lower():
            results.append(s)

    if not results:
        print_warning(f"No students found matching '{keyword}'.")
    else:
        print_success(f"Found {len(results)} student(s):")
        headers = ["Student ID", "Name", "Branch", "Year", "Books Issued"]
        rows    = [[s.student_id, s.name[:20], s.branch, s.year,
                    len(s.books_issued)] for s in results]
        print_table(headers, rows)

    press_enter_to_continue()


def update_student():
    """Updates personal details of a registered student"""
    print_header("UPDATE STUDENT DETAILS")

    student_id = get_input("Enter Student ID to update (e.g., STU001): ")
    student    = db.find_student_by_id(student_id)

    if not student:
        print_error(f"Student ID '{student_id}' not found.")
        press_enter_to_continue()
        return

    print(f"\n  {Colors.BOLD}Current Details:{Colors.RESET}")
    print(f"  Name   : {student.name}")
    print(f"  Email  : {student.email}")
    print(f"  Phone  : {student.phone}")
    print(f"  Branch : {student.branch}")
    print(f"  Year   : {student.year}")
    print(f"\n  {Colors.YELLOW}Press Enter to keep current value.{Colors.RESET}\n")

    new_name   = get_input(f"New Name   [{student.name}]: ",   required=False) or student.name
    new_email  = get_input(f"New Email  [{student.email}]: ",  required=False) or student.email
    new_phone  = get_input(f"New Phone  [{student.phone}]: ",  required=False) or student.phone
    new_branch = get_input(f"New Branch [{student.branch}]: ", required=False) or student.branch
    new_yr_str = input(f"{Colors.CYAN}  New Year   [{student.year}]: {Colors.RESET}").strip()
    new_year   = int(new_yr_str) if new_yr_str.isdigit() else student.year

    students = db.load_all_students()
    for i, s in enumerate(students):
        if s.student_id == student.student_id:
            students[i].name   = new_name
            students[i].email  = new_email
            students[i].phone  = new_phone
            students[i].branch = new_branch
            students[i].year   = new_year
            break

    if db.save_all_students(students):
        print_success(f"Student '{student_id}' updated successfully!")
    else:
        print_error("Failed to update student.")

    press_enter_to_continue()


def delete_student():
    """
    Deletes a student from the library database.

    SAFETY CHECKS:
        ✓ Student must exist
        ✓ Cannot delete if student has books currently issued
        ✓ Asks for confirmation
    """
    print_header("DELETE STUDENT RECORD")

    student_id = get_input("Enter Student ID to delete (e.g., STU001): ")
    student    = db.find_student_by_id(student_id)

    if not student:
        print_error(f"Student ID '{student_id}' not found.")
        press_enter_to_continue()
        return

    print(f"\n  Student: {student}")

    if student.books_issued:
        print_warning(f"Cannot delete! Student has {len(student.books_issued)} book(s) currently issued.")
        print_info("Ask student to return all books first.")
        press_enter_to_continue()
        return

    if not confirm_action(f"Permanently delete student '{student.name}'?"):
        print_info("Delete cancelled.")
        press_enter_to_continue()
        return

    students = db.load_all_students()
    students = [s for s in students if s.student_id != student.student_id]

    if db.save_all_students(students):
        print_success(f"Student '{student.name}' deleted!")
    else:
        print_error("Failed to delete student.")

    press_enter_to_continue()


# =============================================================
#  SECTION 3: ISSUE AND RETURN MANAGEMENT
# =============================================================

def issue_book():
    """
    Issues (lends) a book to a student.

    VALIDATION CHECKS:
        ✓ Student ID must exist
        ✓ Student must not have exceeded max books limit (3)
        ✓ Book ID must exist
        ✓ At least one copy of the book must be available

    WHAT HAPPENS:
        1. A new Transaction is created with status "ISSUED"
        2. Book's available_copies is reduced by 1
        3. Transaction ID is added to student's books_issued list
        4. Due date is set to today + 14 days

    Example:
        Student ID : STU001       → Ravi Kumar Sharma (CSE - Year 2)
        Book ID    : BK001        → Introduction to Python
        Issue Date : 25-Mar-2026
        Due Date   : 08-Apr-2026  (14 days later)
        Transaction: TXN001 created
    """
    print_header("ISSUE BOOK TO STUDENT")

    # ── Step 1: Find and validate student ──
    student_id = get_input("Enter Student ID (e.g., STU001): ")
    student    = db.find_student_by_id(student_id)

    if not student:
        print_error(f"Student '{student_id}' not found. Register the student first.")
        press_enter_to_continue()
        return

    if not student.can_borrow(MAX_BOOKS_PER_STUDENT):
        print_warning(
            f"Student '{student.name}' already has {len(student.books_issued)} books issued.\n"
            f"  Maximum allowed is {MAX_BOOKS_PER_STUDENT} books at a time."
        )
        press_enter_to_continue()
        return

    print_success(f"Student: {student.name} | {student.branch} - Year {student.year}"
                  f" | Books currently issued: {len(student.books_issued)}")

    # ── Step 2: Find and validate book ──
    book_id = get_input("Enter Book ID to issue (e.g., BK001): ")
    book    = db.find_book_by_id(book_id)

    if not book:
        print_error(f"Book '{book_id}' not found.")
        press_enter_to_continue()
        return

    if not book.is_available():
        print_warning(
            f"Book '{book.title}' is NOT available.\n"
            f"  All {book.total_copies} copies are currently issued."
        )
        press_enter_to_continue()
        return

    print_success(f"Book: {book.title} | Author: {book.author} | Available: {book.available_copies}")

    # ── Step 3: Calculate dates ──
    today      = datetime.now()
    issue_date = today.strftime("%Y-%m-%d")
    due_date   = (today + timedelta(days=ISSUE_DAYS)).strftime("%Y-%m-%d")

    # ── Step 4: Show issue summary and confirm ──
    print(f"\n  {'─'*52}")
    print(f"  {Colors.BOLD}  ISSUE CONFIRMATION{Colors.RESET}")
    print(f"  {'─'*52}")
    print(f"  Student    : {student.name} ({student_id})")
    print(f"  Book       : {book.title} ({book_id})")
    print(f"  Issue Date : {Colors.GREEN}{format_date(issue_date)}{Colors.RESET}")
    print(f"  Due Date   : {Colors.YELLOW}{format_date(due_date)}{Colors.RESET} ({ISSUE_DAYS} days)")
    print(f"  Fine Rate  : Rs. {FINE_PER_DAY}/day after due date")
    print(f"  {'─'*52}")

    if not confirm_action("Confirm issue?"):
        print_info("Issue cancelled.")
        press_enter_to_continue()
        return

    # ── Step 5: Create transaction and update records ──
    txn_id          = db.get_next_id("transaction")
    new_transaction = Transaction(
        transaction_id=txn_id,
        book_id=book_id,
        student_id=student_id,
        issue_date=issue_date,
        due_date=due_date,
        status="ISSUED"
    )

    # Reduce available copies of the book
    books = db.load_all_books()
    for i, b in enumerate(books):
        if b.book_id == book_id:
            books[i].available_copies -= 1
            break

    # Add transaction ID to student's issued list
    students = db.load_all_students()
    for i, s in enumerate(students):
        if s.student_id == student_id:
            students[i].books_issued.append(txn_id)
            break

    # Add new transaction to list
    transactions = db.load_all_transactions()
    transactions.append(new_transaction)

    # Save all three files
    db.save_all_books(books)
    db.save_all_students(students)
    db.save_all_transactions(transactions)

    print_success(f"Book issued successfully!")
    print(f"  {Colors.CYAN}Transaction ID : {Colors.BOLD}{txn_id}{Colors.RESET}")
    print(f"  Due Date       : {Colors.YELLOW}{format_date(due_date)}{Colors.RESET}")
    print_info("Remind student to return book by the due date to avoid fines.")

    press_enter_to_continue()


def return_book():
    """
    Processes the return of a book from a student.

    HOW FINE IS CALCULATED:
        Fine = (Today's Date - Due Date) × Rs. 5 per day
        Fine is charged ONLY if returned AFTER the due date.

    Example:
        Transaction ID : TXN001
        Due Date       : 08-Apr-2026
        Return Date    : 12-Apr-2026
        Days Overdue   : 4 days
        Fine = 4 × Rs. 5 = Rs. 20
    """
    print_header("RETURN BOOK")

    txn_id      = get_input("Enter Transaction ID (e.g., TXN001): ")
    transaction = db.find_transaction_by_id(txn_id)

    if not transaction:
        print_error(f"Transaction ID '{txn_id}' not found.")
        press_enter_to_continue()
        return

    if transaction.status == "RETURNED":
        print_warning(f"Transaction '{txn_id}' is already marked as RETURNED.")
        press_enter_to_continue()
        return

    # Get details for display
    student     = db.find_student_by_id(transaction.student_id)
    book        = db.find_book_by_id(transaction.book_id)

    # Calculate fine
    days_late   = transaction.days_overdue()
    fine        = transaction.calculate_fine(FINE_PER_DAY)
    return_date = datetime.now().strftime("%Y-%m-%d")

    # ── Show return summary ──
    print(f"\n  {'─'*55}")
    print(f"  {Colors.BOLD}  RETURN SUMMARY{Colors.RESET}")
    print(f"  {'─'*55}")
    print(f"  Transaction : {txn_id}")
    print(f"  Student     : {student.name if student else transaction.student_id}")
    print(f"  Book        : {book.title if book else transaction.book_id}")
    print(f"  Issue Date  : {format_date(transaction.issue_date)}")
    print(f"  Due Date    : {format_date(transaction.due_date)}")
    print(f"  Return Date : {Colors.GREEN}{format_date(return_date)}{Colors.RESET}")

    if days_late > 0:
        print(f"\n  {Colors.RED}  LATE RETURN: {days_late} day(s) overdue!{Colors.RESET}")
        print(f"  Fine Rate   : Rs. {FINE_PER_DAY:.2f} per day")
        print(f"  {Colors.RED}  TOTAL FINE  : Rs. {fine:.2f}{Colors.RESET}")
    else:
        print(f"\n  {Colors.GREEN}  Returned on time! No fine charged.{Colors.RESET}")

    print(f"  {'─'*55}")

    if not confirm_action("Confirm return?"):
        print_info("Return cancelled.")
        press_enter_to_continue()
        return

    # ── Update transaction ──
    transactions = db.load_all_transactions()
    for i, t in enumerate(transactions):
        if t.transaction_id == txn_id:
            transactions[i].return_date = return_date
            transactions[i].fine_amount = fine
            transactions[i].status      = "RETURNED"
            break

    # ── Restore book availability ──
    books = db.load_all_books()
    for i, b in enumerate(books):
        if b.book_id == transaction.book_id:
            books[i].available_copies += 1
            break

    # ── Remove transaction from student's issued list ──
    students = db.load_all_students()
    for i, s in enumerate(students):
        if s.student_id == transaction.student_id:
            if txn_id in students[i].books_issued:
                students[i].books_issued.remove(txn_id)
            break

    # Save all three files
    db.save_all_transactions(transactions)
    db.save_all_books(books)
    db.save_all_students(students)

    print_success("Book returned successfully!")
    if fine > 0:
        print_warning(f"Collect fine of Rs. {fine:.2f} from the student.")

    press_enter_to_continue()


def view_issued_books():
    """
    Displays all books that are currently issued (not yet returned).
    Highlights overdue books in the status column.
    """
    print_header("CURRENTLY ISSUED BOOKS")

    transactions = db.load_all_transactions()
    issued       = [t for t in transactions if t.status == "ISSUED"]

    if not issued:
        print(f"\n  {Colors.GREEN}  All books are returned! No books currently issued.{Colors.RESET}")
        press_enter_to_continue()
        return

    headers = ["TXN ID", "Student", "Book", "Issue Date", "Due Date", "Status"]
    rows    = []

    for t in issued:
        student = db.find_student_by_id(t.student_id)
        book    = db.find_book_by_id(t.book_id)
        status  = f"OVERDUE ({t.days_overdue()}d)" if t.is_overdue() else "On Time"

        rows.append([
            t.transaction_id,
            student.name[:16] if student else t.student_id,
            book.title[:16]   if book    else t.book_id,
            format_date(t.issue_date),
            format_date(t.due_date),
            status
        ])

    print_table(headers, rows)

    overdue_count = sum(1 for t in issued if t.is_overdue())
    if overdue_count > 0:
        print(f"  {Colors.RED}Overdue books: {overdue_count}{Colors.RESET}\n")

    press_enter_to_continue()
