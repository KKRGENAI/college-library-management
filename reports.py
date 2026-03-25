# =============================================================
# FILE: reports.py
# PURPOSE: Generate various library reports and statistics
# PROJECT: College Library Management System
# DEVELOPED BY: KKR Gen AI Innovations
# WEBSITE: https://kkrgenaiinnovations.com/
# =============================================================
#
# This file contains all report-related functions.
# Reports help the librarian understand the current state of the library:
#   - Which books are available?
#   - Which books are overdue?
#   - What is the transaction history of a student?
#   - How much fine has been collected?
# =============================================================

import database as db
from utils import (
    print_header, print_info, print_warning, print_table,
    press_enter_to_continue, Colors, format_date, get_input, print_error
)


# ─────────────────────────────────────────────────────────────
# REPORT 1: All Books
# ─────────────────────────────────────────────────────────────

def report_all_books():
    """
    Report: Shows ALL books in the library with full details.
    Also shows a summary (total titles, copies, availability).
    """
    print_header("REPORT: ALL BOOKS IN LIBRARY")

    books = db.load_all_books()
    if not books:
        print_warning("No books found in library.")
        press_enter_to_continue()
        return

    headers = ["Book ID", "Title", "Author", "Category", "Year", "Total", "Available", "ISBN"]
    rows    = [[b.book_id, b.title[:20], b.author[:15],
                b.category[:12], b.year, b.total_copies,
                b.available_copies, b.isbn or "N/A"]
               for b in books]

    print_table(headers, rows)

    # Summary statistics
    total_titles   = len(books)
    total_copies   = sum(b.total_copies     for b in books)
    avail_copies   = sum(b.available_copies for b in books)
    issued_copies  = total_copies - avail_copies

    print(f"  {Colors.BOLD}{'─'*40}{Colors.RESET}")
    print(f"  {Colors.BOLD}SUMMARY{Colors.RESET}")
    print(f"  {'─'*40}")
    print(f"  Total Unique Titles  : {Colors.CYAN}{total_titles}{Colors.RESET}")
    print(f"  Total Physical Copies: {Colors.CYAN}{total_copies}{Colors.RESET}")
    print(f"  Currently Available  : {Colors.GREEN}{avail_copies}{Colors.RESET}")
    print(f"  Currently Issued     : {Colors.YELLOW}{issued_copies}{Colors.RESET}\n")

    press_enter_to_continue()


# ─────────────────────────────────────────────────────────────
# REPORT 2: Available Books
# ─────────────────────────────────────────────────────────────

def report_available_books():
    """
    Report: Shows only books that have copies available for issue right now.
    Useful when a student asks "what books can I borrow today?"
    """
    print_header("REPORT: BOOKS AVAILABLE FOR ISSUE")

    books     = db.load_all_books()
    available = [b for b in books if b.is_available()]

    if not available:
        print_warning("No books are currently available. All copies are issued.")
        press_enter_to_continue()
        return

    headers = ["Book ID", "Title", "Author", "Category", "Year", "Available Copies"]
    rows    = [[b.book_id, b.title[:22], b.author[:18],
                b.category[:15], b.year, b.available_copies]
               for b in available]

    print_table(headers, rows)
    press_enter_to_continue()


# ─────────────────────────────────────────────────────────────
# REPORT 3: Overdue Books and Fines
# ─────────────────────────────────────────────────────────────

def report_overdue_books():
    """
    Report: Shows all books that are overdue (past due date, not yet returned).
    Calculates the pending fine for each overdue book.

    This is important for the librarian to:
        - Follow up with students who haven't returned books
        - Know the total pending fines
    """
    print_header("REPORT: OVERDUE BOOKS & PENDING FINES")

    transactions = db.load_all_transactions()
    overdue      = [t for t in transactions if t.status == "ISSUED" and t.is_overdue()]

    if not overdue:
        print(f"\n  {Colors.GREEN}  Great news! No overdue books. All books returned on time.{Colors.RESET}\n")
        press_enter_to_continue()
        return

    headers     = ["TXN ID", "Student Name", "Book Title", "Due Date", "Days Late", "Fine (Rs.)"]
    rows        = []
    total_fine  = 0.0

    for t in overdue:
        student = db.find_student_by_id(t.student_id)
        book    = db.find_book_by_id(t.book_id)
        days    = t.days_overdue()
        fine    = t.calculate_fine()
        total_fine += fine

        rows.append([
            t.transaction_id,
            student.name[:18] if student else t.student_id,
            book.title[:18]   if book    else t.book_id,
            format_date(t.due_date),
            f"{days} days",
            f"Rs. {fine:.2f}"
        ])

    print_table(headers, rows)
    print(f"  {Colors.RED}{Colors.BOLD}  Total Pending Fines: Rs. {total_fine:.2f}{Colors.RESET}\n")
    press_enter_to_continue()


# ─────────────────────────────────────────────────────────────
# REPORT 4: Student Transaction History
# ─────────────────────────────────────────────────────────────

def report_student_history():
    """
    Report: Shows complete borrowing history of one specific student.
    Shows all books they've ever borrowed, along with issue/return dates and fines.
    """
    print_header("STUDENT TRANSACTION HISTORY")

    student_id = get_input("Enter Student ID (e.g., STU001): ")
    student    = db.find_student_by_id(student_id)

    if not student:
        print_error(f"Student ID '{student_id}' not found.")
        press_enter_to_continue()
        return

    # Display student profile
    print(f"\n  {Colors.BOLD}Student Profile:{Colors.RESET}")
    print(f"  Name   : {Colors.CYAN}{student.name}{Colors.RESET}")
    print(f"  Branch : {student.branch}  |  Year: {student.year}")
    print(f"  Email  : {student.email}")
    print(f"  Books currently issued: {len(student.books_issued)}\n")

    # Get all transactions for this student
    transactions   = db.load_all_transactions()
    student_txns   = [t for t in transactions if t.student_id == student_id]

    if not student_txns:
        print_warning("No borrowing history for this student.")
        press_enter_to_continue()
        return

    headers = ["TXN ID", "Book Title", "Issue Date", "Due Date", "Return Date", "Fine", "Status"]
    rows    = []

    for t in student_txns:
        book = db.find_book_by_id(t.book_id)
        rows.append([
            t.transaction_id,
            book.title[:18] if book else t.book_id,
            format_date(t.issue_date),
            format_date(t.due_date),
            format_date(t.return_date) if t.return_date else "Not Returned",
            f"Rs. {t.fine_amount:.2f}",
            t.status
        ])

    print_table(headers, rows)

    # Total fines paid by this student
    total_paid = sum(t.fine_amount for t in student_txns)
    if total_paid > 0:
        print(f"  Total fines paid by {student.name}: Rs. {total_paid:.2f}\n")

    press_enter_to_continue()


# ─────────────────────────────────────────────────────────────
# REPORT 5: All Transactions
# ─────────────────────────────────────────────────────────────

def report_all_transactions():
    """
    Report: Shows every single transaction ever made.
    Includes both ISSUED and RETURNED transactions.
    """
    print_header("REPORT: ALL TRANSACTIONS")

    transactions = db.load_all_transactions()

    if not transactions:
        print_warning("No transactions recorded yet.")
        press_enter_to_continue()
        return

    headers = ["TXN ID", "Book ID", "Student ID", "Issue Date",
               "Due Date", "Return Date", "Fine", "Status"]
    rows    = [[
        t.transaction_id, t.book_id, t.student_id,
        format_date(t.issue_date),
        format_date(t.due_date),
        format_date(t.return_date) if t.return_date else "-",
        f"Rs. {t.fine_amount:.2f}",
        t.status
    ] for t in transactions]

    print_table(headers, rows)

    # Summary
    issued       = sum(1 for t in transactions if t.status == "ISSUED")
    returned     = sum(1 for t in transactions if t.status == "RETURNED")
    total_fines  = sum(t.fine_amount for t in transactions)

    print(f"  Currently Issued    : {Colors.YELLOW}{issued}{Colors.RESET}")
    print(f"  Total Returned      : {Colors.GREEN}{returned}{Colors.RESET}")
    print(f"  Total Fines Paid    : {Colors.CYAN}Rs. {total_fines:.2f}{Colors.RESET}\n")

    press_enter_to_continue()


# ─────────────────────────────────────────────────────────────
# REPORT 6: Library Statistics Dashboard
# ─────────────────────────────────────────────────────────────

def show_library_statistics():
    """
    Dashboard: Shows a complete overview of the library's current state.
    Includes books, students, transactions, and category breakdown.

    This is useful for the librarian to get a quick status of the library.
    """
    print_header("LIBRARY STATISTICS DASHBOARD")

    books        = db.load_all_books()
    students     = db.load_all_students()
    transactions = db.load_all_transactions()

    # Book stats
    total_titles  = len(books)
    total_copies  = sum(b.total_copies     for b in books)
    avail_copies  = sum(b.available_copies for b in books)
    issued_copies = total_copies - avail_copies

    # Student stats
    total_students  = len(students)
    active_students = sum(1 for s in students if len(s.books_issued) > 0)

    # Transaction stats
    total_txns   = len(transactions)
    issued_txns  = sum(1 for t in transactions if t.status == "ISSUED")
    returned_txns= sum(1 for t in transactions if t.status == "RETURNED")
    overdue_txns = sum(1 for t in transactions if t.status == "ISSUED" and t.is_overdue())
    total_fines  = sum(t.fine_amount for t in transactions)

    # Category breakdown
    categories = {}
    for b in books:
        categories[b.category] = categories.get(b.category, 0) + 1

    # ── Display dashboard ──
    print(f"\n  {Colors.BOLD}{'─'*48}{Colors.RESET}")
    print(f"  {Colors.BOLD}  BOOKS{Colors.RESET}")
    print(f"  {'─'*48}")
    print(f"  Total Unique Titles      : {Colors.CYAN}{total_titles}{Colors.RESET}")
    print(f"  Total Physical Copies    : {Colors.CYAN}{total_copies}{Colors.RESET}")
    print(f"  Available for Issue      : {Colors.GREEN}{avail_copies}{Colors.RESET}")
    print(f"  Currently Issued         : {Colors.YELLOW}{issued_copies}{Colors.RESET}")

    print(f"\n  {Colors.BOLD}  STUDENTS{Colors.RESET}")
    print(f"  {'─'*48}")
    print(f"  Total Registered         : {Colors.CYAN}{total_students}{Colors.RESET}")
    print(f"  Students with Books      : {Colors.YELLOW}{active_students}{Colors.RESET}")

    print(f"\n  {Colors.BOLD}  TRANSACTIONS{Colors.RESET}")
    print(f"  {'─'*48}")
    print(f"  Total Transactions       : {Colors.CYAN}{total_txns}{Colors.RESET}")
    print(f"  Currently Issued         : {Colors.YELLOW}{issued_txns}{Colors.RESET}")
    print(f"  Total Returned           : {Colors.GREEN}{returned_txns}{Colors.RESET}")
    print(f"  Overdue (not returned)   : {Colors.RED}{overdue_txns}{Colors.RESET}")
    print(f"  Total Fines Collected    : {Colors.CYAN}Rs. {total_fines:.2f}{Colors.RESET}")

    if categories:
        print(f"\n  {Colors.BOLD}  BOOKS BY CATEGORY{Colors.RESET}")
        print(f"  {'─'*48}")
        for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
            bar = "█" * count
            print(f"  {cat:<22} : {Colors.CYAN}{bar}{Colors.RESET} ({count})")

    print()
    press_enter_to_continue()
