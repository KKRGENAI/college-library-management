# =============================================================
# FILE: main.py
# PURPOSE: Main entry point - Application startup and menus
# PROJECT: College Library Management System
# DEVELOPED BY: KKR Gen AI Innovations
# WEBSITE: https://kkrgenaiinnovations.com/
# =============================================================
#
# HOW THE APPLICATION WORKS:
# ----------------------------
# This file is the STARTING POINT of the program.
# When you run: python main.py
#
# It does the following:
#   1. Initializes the database (creates data/ folder and JSON files)
#   2. Shows the main menu
#   3. User picks an option → goes to sub-menu → does the task
#   4. Comes back to main menu until user chooses Exit
#
# MENU STRUCTURE:
#
#   MAIN MENU
#   ├── 1. Book Management
#   │       ├── Add New Book
#   │       ├── View All Books
#   │       ├── Search Books
#   │       ├── Update Book Details
#   │       └── Delete Book
#   │
#   ├── 2. Student Management
#   │       ├── Register New Student
#   │       ├── View All Students
#   │       ├── Search Students
#   │       ├── Update Student Details
#   │       └── Delete Student Record
#   │
#   ├── 3. Issue / Return Book
#   │       ├── Issue Book to Student
#   │       ├── Return Book
#   │       └── View All Issued Books
#   │
#   ├── 4. Reports & Statistics
#   │       ├── All Books Report
#   │       ├── Available Books
#   │       ├── Overdue Books & Fines
#   │       ├── Student Transaction History
#   │       ├── All Transactions
#   │       └── Library Statistics Dashboard
#   │
#   ├── 5. Load Sample Data (For Testing)
#   └── 0. Exit
# =============================================================

import sys

import database as db
import library as lib
import reports as rep
import sample_data
from utils import (
    clear_screen, print_banner, print_header, print_info,
    get_menu_choice, Colors, press_enter_to_continue
)


# =============================================================
# SUB-MENU: BOOK MANAGEMENT
# =============================================================

def book_management_menu():
    """
    Sub-menu for all book-related operations.
    Loops until user chooses '0' (Back to Main Menu).
    """
    while True:
        clear_screen()
        print_header("BOOK MANAGEMENT")
        print(f"""
  {Colors.CYAN}1.{Colors.RESET} Add New Book
  {Colors.CYAN}2.{Colors.RESET} View All Books
  {Colors.CYAN}3.{Colors.RESET} Search Books
  {Colors.CYAN}4.{Colors.RESET} Update Book Details
  {Colors.CYAN}5.{Colors.RESET} Delete Book
  {Colors.CYAN}0.{Colors.RESET} Back to Main Menu
        """)

        choice = get_menu_choice(5)

        if   choice == 1: lib.add_book()
        elif choice == 2: lib.view_all_books()
        elif choice == 3: lib.search_books()
        elif choice == 4: lib.update_book()
        elif choice == 5: lib.delete_book()
        elif choice == 0: break


# =============================================================
# SUB-MENU: STUDENT MANAGEMENT
# =============================================================

def student_management_menu():
    """
    Sub-menu for all student-related operations.
    Loops until user chooses '0' (Back to Main Menu).
    """
    while True:
        clear_screen()
        print_header("STUDENT MANAGEMENT")
        print(f"""
  {Colors.CYAN}1.{Colors.RESET} Register New Student
  {Colors.CYAN}2.{Colors.RESET} View All Students
  {Colors.CYAN}3.{Colors.RESET} Search Students
  {Colors.CYAN}4.{Colors.RESET} Update Student Details
  {Colors.CYAN}5.{Colors.RESET} Delete Student Record
  {Colors.CYAN}0.{Colors.RESET} Back to Main Menu
        """)

        choice = get_menu_choice(5)

        if   choice == 1: lib.register_student()
        elif choice == 2: lib.view_all_students()
        elif choice == 3: lib.search_students()
        elif choice == 4: lib.update_student()
        elif choice == 5: lib.delete_student()
        elif choice == 0: break


# =============================================================
# SUB-MENU: ISSUE / RETURN
# =============================================================

def issue_return_menu():
    """
    Sub-menu for book issue and return operations.
    """
    while True:
        clear_screen()
        print_header("ISSUE / RETURN BOOK")
        print(f"""
  {Colors.CYAN}1.{Colors.RESET} Issue Book to Student
  {Colors.CYAN}2.{Colors.RESET} Return Book from Student
  {Colors.CYAN}3.{Colors.RESET} View All Currently Issued Books
  {Colors.CYAN}0.{Colors.RESET} Back to Main Menu
        """)

        choice = get_menu_choice(3)

        if   choice == 1: lib.issue_book()
        elif choice == 2: lib.return_book()
        elif choice == 3: lib.view_issued_books()
        elif choice == 0: break


# =============================================================
# SUB-MENU: REPORTS
# =============================================================

def reports_menu():
    """
    Sub-menu for all report and statistics options.
    """
    while True:
        clear_screen()
        print_header("REPORTS & STATISTICS")
        print(f"""
  {Colors.CYAN}1.{Colors.RESET} All Books Report
  {Colors.CYAN}2.{Colors.RESET} Available Books (Ready to Issue)
  {Colors.CYAN}3.{Colors.RESET} Overdue Books & Pending Fines
  {Colors.CYAN}4.{Colors.RESET} Student Transaction History
  {Colors.CYAN}5.{Colors.RESET} All Transactions (Complete History)
  {Colors.CYAN}6.{Colors.RESET} Library Statistics Dashboard
  {Colors.CYAN}0.{Colors.RESET} Back to Main Menu
        """)

        choice = get_menu_choice(6)

        if   choice == 1: rep.report_all_books()
        elif choice == 2: rep.report_available_books()
        elif choice == 3: rep.report_overdue_books()
        elif choice == 4: rep.report_student_history()
        elif choice == 5: rep.report_all_transactions()
        elif choice == 6: rep.show_library_statistics()
        elif choice == 0: break


# =============================================================
# MAIN MENU
# =============================================================

def main_menu():
    """
    The primary menu shown after the application banner.
    This is the central hub — all features are accessible from here.
    """
    while True:
        clear_screen()
        print_banner()

        print(f"""
  {Colors.BOLD}MAIN MENU{Colors.RESET}
  {'─' * 42}

  {Colors.CYAN}1.{Colors.RESET} Book Management
  {Colors.CYAN}2.{Colors.RESET} Student Management
  {Colors.CYAN}3.{Colors.RESET} Issue / Return Book
  {Colors.CYAN}4.{Colors.RESET} Reports & Statistics
  {Colors.CYAN}5.{Colors.RESET} Load Sample Data  {Colors.YELLOW}(For Testing){Colors.RESET}
  {Colors.CYAN}0.{Colors.RESET} Exit

  {'─' * 42}
        """)

        choice = get_menu_choice(5)

        if   choice == 1:
            book_management_menu()
        elif choice == 2:
            student_management_menu()
        elif choice == 3:
            issue_return_menu()
        elif choice == 4:
            reports_menu()
        elif choice == 5:
            clear_screen()
            sample_data.load_sample_data()
        elif choice == 0:
            # Exit the application
            clear_screen()
            print_banner()
            print(f"\n  {Colors.GREEN}Thank you for using College Library Management System!{Colors.RESET}")
            print(f"\n  {Colors.BOLD}Developed by:{Colors.RESET} KKR Gen AI Innovations")
            print(f"  {Colors.BOLD}Website     :{Colors.RESET} https://kkrgenaiinnovations.com/")
            print(f"  {Colors.BOLD}WhatsApp    :{Colors.RESET} +1 470-861-6312")
            print(f"  {Colors.BOLD}Email       :{Colors.RESET} info@kkrgenaiinnovations.com")
            print(f"\n  {Colors.CYAN}Follow us on Social Media:{Colors.RESET}")
            print(f"  Twitter    : https://x.com/kkr_genai_")
            print(f"  Facebook   : https://www.facebook.com/kkrgenaiinnovations")
            print(f"  Instagram  : https://www.instagram.com/kkrgenaiinnovations/")
            print(f"  LinkedIn   : https://www.linkedin.com/company/kkr-genai-innovations/")
            print(f"\n  {Colors.YELLOW}Empowering Tomorrow!{Colors.RESET}\n")
            sys.exit(0)


# =============================================================
# APPLICATION ENTRY POINT
# =============================================================

if __name__ == "__main__":
    """
    This block runs ONLY when you execute: python main.py
    It does NOT run if this file is imported by another module.

    Steps:
        1. Initialize database (create files if not exist)
        2. Start the main menu loop
    """
    # Step 1: Set up data storage files
    db.initialize_database()

    # Step 2: Launch the main menu (keeps running until user exits)
    main_menu()
