# =============================================================
# FILE: database.py
# PURPOSE: Handle all data storage using JSON files
# PROJECT: College Library Management System
# DEVELOPED BY: KKR Gen AI Innovations
# WEBSITE: https://kkrgenaiinnovations.com/
# =============================================================
#
# WHY JSON FILES (not a real database)?
# ----------------------------------------
# For this student project we store data in simple JSON files.
# JSON (JavaScript Object Notation) is a text format that stores
# data in a human-readable way using { key: value } pairs.
#
# This is good for learning because:
#   ✓ No database software to install
#   ✓ You can open the file in Notepad and see the data
#   ✓ Easy to understand what's happening
#   ✓ Python has built-in json library
#
# In a real production system, you would use:
#   → MySQL, PostgreSQL, SQLite, or MongoDB
# =============================================================

import json
import os
from typing import List, Any

from models import Book, Student, Transaction
from utils import print_error, print_info


# ─────────────────────────────────────────────────────────────
# FILE PATH CONSTANTS
# ─────────────────────────────────────────────────────────────
# These are the paths to all our data files.
# All files are stored inside the "data/" folder.

DATA_DIR          = "data"
BOOKS_FILE        = os.path.join(DATA_DIR, "books.json")
STUDENTS_FILE     = os.path.join(DATA_DIR, "students.json")
TRANSACTIONS_FILE = os.path.join(DATA_DIR, "transactions.json")
COUNTERS_FILE     = os.path.join(DATA_DIR, "counters.json")


# ─────────────────────────────────────────────────────────────
# DATABASE INITIALIZATION
# ─────────────────────────────────────────────────────────────

def initialize_database():
    """
    Sets up the database when the application starts.
    Creates the 'data/' folder and empty JSON files if they don't exist.

    This function is called ONCE when the program first starts.
    After that, the files already exist so nothing changes.
    """
    # Create the data folder if it doesn't exist
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print_info(f"Created data folder: '{DATA_DIR}/' for storing library data.")

    # Create each JSON file with default empty data if missing
    defaults = [
        (BOOKS_FILE,        []),                                       # Empty list for books
        (STUDENTS_FILE,     []),                                       # Empty list for students
        (TRANSACTIONS_FILE, []),                                       # Empty list for transactions
        (COUNTERS_FILE,     {"book": 0, "student": 0, "transaction": 0})  # Counter starts at 0
    ]

    for file_path, default_data in defaults:
        if not os.path.exists(file_path):
            _save_json(file_path, default_data)


# ─────────────────────────────────────────────────────────────
# LOW-LEVEL JSON FILE OPERATIONS (Private helper functions)
# The underscore _ prefix means "for internal use only"
# ─────────────────────────────────────────────────────────────

def _load_json(file_path: str) -> Any:
    """
    Reads and parses a JSON file from disk.

    Args:
        file_path (str): Path to the JSON file

    Returns:
        list or dict: The parsed data from the file.
                      Returns empty list [] if file is missing or invalid.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print_error(f"Data file not found: {file_path}")
        return []
    except json.JSONDecodeError:
        print_error(f"Corrupted data file: {file_path}. Please check the file.")
        return []


def _save_json(file_path: str, data: Any) -> bool:
    """
    Writes data to a JSON file on disk.
    indent=4 makes the JSON file human-readable (nicely formatted).

    Args:
        file_path (str): Path to the JSON file
        data: Data to save (list or dict)

    Returns:
        bool: True if saved successfully, False if there was an error
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print_error(f"Could not save data to {file_path}: {e}")
        return False


# ─────────────────────────────────────────────────────────────
# AUTO-INCREMENT ID GENERATOR
# ─────────────────────────────────────────────────────────────

def get_next_id(entity_type: str) -> str:
    """
    Generates a unique sequential ID for a new record.
    Works like an auto-increment primary key in a database.

    Each time you add a book, student, or transaction, this function
    increments the counter and returns a formatted ID.

    Args:
        entity_type (str): "book", "student", or "transaction"

    Returns:
        str: Formatted ID string

    Examples:
        get_next_id("book")        → "BK001", "BK002", "BK003" ...
        get_next_id("student")     → "STU001", "STU002" ...
        get_next_id("transaction") → "TXN001", "TXN002" ...
    """
    # Load current counters
    counters = _load_json(COUNTERS_FILE)
    if not isinstance(counters, dict):
        counters = {"book": 0, "student": 0, "transaction": 0}

    # Increment the counter for this entity type
    counters[entity_type] = counters.get(entity_type, 0) + 1

    # Save updated counters back to file
    _save_json(COUNTERS_FILE, counters)

    # Format the ID with the correct prefix and zero-padding
    # :03d means: minimum 3 digits, padded with zeros
    # e.g., 1 → "001", 12 → "012", 123 → "123"
    prefixes = {
        "book":        "BK",
        "student":     "STU",
        "transaction": "TXN"
    }
    prefix = prefixes.get(entity_type, "ID")
    return f"{prefix}{counters[entity_type]:03d}"


# ─────────────────────────────────────────────────────────────
# BOOK DATABASE OPERATIONS
# ─────────────────────────────────────────────────────────────

def load_all_books() -> List[Book]:
    """
    Loads all books from the JSON file and returns them as a list of Book objects.

    Returns:
        List[Book]: List of all Book objects in the library
    """
    data = _load_json(BOOKS_FILE)
    return [Book.from_dict(item) for item in data] if data else []


def save_all_books(books: List[Book]) -> bool:
    """
    Saves the complete list of books to the JSON file.
    This OVERWRITES the entire books.json file each time.

    Args:
        books (List[Book]): List of all Book objects to save

    Returns:
        bool: True if saved successfully
    """
    return _save_json(BOOKS_FILE, [book.to_dict() for book in books])


def find_book_by_id(book_id: str) -> Book:
    """
    Finds and returns a single book by its ID.

    Args:
        book_id (str): The book ID to search for (case-insensitive)

    Returns:
        Book: The matching Book object, or None if not found
    """
    for book in load_all_books():
        if book.book_id.upper() == book_id.strip().upper():
            return book
    return None


# ─────────────────────────────────────────────────────────────
# STUDENT DATABASE OPERATIONS
# ─────────────────────────────────────────────────────────────

def load_all_students() -> List[Student]:
    """Loads all students from JSON file and returns as list of Student objects"""
    data = _load_json(STUDENTS_FILE)
    return [Student.from_dict(item) for item in data] if data else []


def save_all_students(students: List[Student]) -> bool:
    """Saves the complete list of students to the JSON file"""
    return _save_json(STUDENTS_FILE, [s.to_dict() for s in students])


def find_student_by_id(student_id: str) -> Student:
    """
    Finds and returns a single student by their ID.

    Args:
        student_id (str): The student ID to search for

    Returns:
        Student: The matching Student object, or None if not found
    """
    for student in load_all_students():
        if student.student_id.upper() == student_id.strip().upper():
            return student
    return None


# ─────────────────────────────────────────────────────────────
# TRANSACTION DATABASE OPERATIONS
# ─────────────────────────────────────────────────────────────

def load_all_transactions() -> List[Transaction]:
    """Loads all transactions from JSON file and returns as list of Transaction objects"""
    data = _load_json(TRANSACTIONS_FILE)
    return [Transaction.from_dict(item) for item in data] if data else []


def save_all_transactions(transactions: List[Transaction]) -> bool:
    """Saves the complete list of transactions to the JSON file"""
    return _save_json(TRANSACTIONS_FILE, [t.to_dict() for t in transactions])


def find_transaction_by_id(txn_id: str) -> Transaction:
    """
    Finds and returns a single transaction by its ID.

    Args:
        txn_id (str): The transaction ID to search for

    Returns:
        Transaction: The matching Transaction object, or None if not found
    """
    for txn in load_all_transactions():
        if txn.transaction_id.upper() == txn_id.strip().upper():
            return txn
    return None
