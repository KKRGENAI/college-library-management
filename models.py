# =============================================================
# FILE: models.py
# PURPOSE: Data models (blueprints) for Book, Student, Transaction
# PROJECT: College Library Management System
# DEVELOPED BY: KKR Gen AI Innovations
# WEBSITE: https://kkrgenaiinnovations.com/
# =============================================================
#
# WHY DO WE NEED MODELS?
# -----------------------
# A model (also called a "class") is like a template or blueprint.
# For example, every book in a library has: title, author, publisher, etc.
# Instead of storing these as separate variables, we create a Book class.
# Then every book in our system is one "object" of that class.
#
# Think of it this way:
#   Class = Blueprint (e.g., the design for a car)
#   Object = Actual thing created from the blueprint (e.g., your specific car)
# =============================================================

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List


# ─────────────────────────────────────────────────────────────
# BOOK MODEL
# ─────────────────────────────────────────────────────────────

@dataclass
class Book:
    """
    Represents a single book in the library.

    @dataclass automatically creates __init__, __repr__, etc.
    So we don't have to write them manually.

    Attributes:
        book_id         : Unique ID assigned by system (e.g., "BK001")
        title           : Title of the book
        author          : Author name
        publisher       : Publisher name
        year            : Year the book was published
        category        : Subject/department (e.g., "Computer Science")
        total_copies    : Total number of copies owned by the library
        available_copies: Copies currently available to borrow
        isbn            : International Standard Book Number (optional)
    """
    book_id: str
    title: str
    author: str
    publisher: str
    year: int
    category: str
    total_copies: int
    available_copies: int
    isbn: str = ""    # Optional field, defaults to empty string

    def to_dict(self) -> dict:
        """
        Converts this Book object into a dictionary.
        This is needed to save the book to a JSON file.

        Returns:
            dict: All book fields as a key-value dictionary
        """
        return {
            "book_id":          self.book_id,
            "title":            self.title,
            "author":           self.author,
            "publisher":        self.publisher,
            "year":             self.year,
            "category":         self.category,
            "total_copies":     self.total_copies,
            "available_copies": self.available_copies,
            "isbn":             self.isbn
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Book':
        """
        Creates a Book object from a dictionary (loaded from JSON file).

        @classmethod means this function belongs to the class itself,
        not to any specific book object.

        Args:
            data (dict): Dictionary loaded from JSON file

        Returns:
            Book: A new Book object with all the loaded values
        """
        return cls(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            publisher=data["publisher"],
            year=data["year"],
            category=data["category"],
            total_copies=data["total_copies"],
            available_copies=data["available_copies"],
            isbn=data.get("isbn", "")    # Use empty string if isbn is missing
        )

    def is_available(self) -> bool:
        """
        Checks if at least one copy is available for borrowing.

        Returns:
            bool: True if available, False if all copies are issued
        """
        return self.available_copies > 0

    def __str__(self) -> str:
        """
        String representation shown when you print a Book object.
        Example: [BK001] Introduction to Python by Mark Lutz
        """
        return f"[{self.book_id}] {self.title} by {self.author}"


# ─────────────────────────────────────────────────────────────
# STUDENT MODEL
# ─────────────────────────────────────────────────────────────

@dataclass
class Student:
    """
    Represents a student registered in the library.

    Attributes:
        student_id  : Unique ID assigned by system (e.g., "STU001")
        name        : Full name of the student
        email       : Email address
        phone       : Phone/mobile number
        branch      : Department (e.g., "CSE", "ECE", "MECH")
        year        : Academic year (1, 2, 3, or 4)
        books_issued: List of Transaction IDs for books currently borrowed.
                      field(default_factory=list) means it starts as empty list []
    """
    student_id: str
    name: str
    email: str
    phone: str
    branch: str
    year: int
    books_issued: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        """Converts Student object to dictionary for JSON storage"""
        return {
            "student_id":   self.student_id,
            "name":         self.name,
            "email":        self.email,
            "phone":        self.phone,
            "branch":       self.branch,
            "year":         self.year,
            "books_issued": self.books_issued
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Student':
        """Creates a Student object from a dictionary (loaded from JSON)"""
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            email=data["email"],
            phone=data["phone"],
            branch=data["branch"],
            year=data["year"],
            books_issued=data.get("books_issued", [])
        )

    def can_borrow(self, max_books: int = 3) -> bool:
        """
        Checks if student is allowed to borrow more books.
        Our library allows maximum 3 books per student at a time.

        Args:
            max_books (int): Maximum books allowed (default: 3)

        Returns:
            bool: True if student can borrow more, False otherwise
        """
        return len(self.books_issued) < max_books

    def __str__(self) -> str:
        """Example: [STU001] Ravi Kumar (CSE - Year 2)"""
        return f"[{self.student_id}] {self.name} ({self.branch} - Year {self.year})"


# ─────────────────────────────────────────────────────────────
# TRANSACTION MODEL
# ─────────────────────────────────────────────────────────────

@dataclass
class Transaction:
    """
    Represents a book issue/return event (transaction).
    Every time a book is issued OR returned, one Transaction record is created.

    Attributes:
        transaction_id : Unique ID (e.g., "TXN001")
        book_id        : ID of the book that was issued
        student_id     : ID of the student who borrowed the book
        issue_date     : Date book was issued ("YYYY-MM-DD" format)
        due_date       : Date by which book must be returned ("YYYY-MM-DD")
        return_date    : Actual date book was returned (None if not returned yet)
        fine_amount    : Fine charged for late return in Rupees
        status         : "ISSUED" (book is out) or "RETURNED" (book is back)
    """
    transaction_id: str
    book_id: str
    student_id: str
    issue_date: str
    due_date: str
    return_date: Optional[str] = None     # None means not yet returned
    fine_amount: float = 0.0
    status: str = "ISSUED"               # Default status when creating a transaction

    def to_dict(self) -> dict:
        """Converts Transaction object to dictionary for JSON storage"""
        return {
            "transaction_id": self.transaction_id,
            "book_id":        self.book_id,
            "student_id":     self.student_id,
            "issue_date":     self.issue_date,
            "due_date":       self.due_date,
            "return_date":    self.return_date,
            "fine_amount":    self.fine_amount,
            "status":         self.status
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Transaction':
        """Creates a Transaction object from a dictionary (loaded from JSON)"""
        return cls(
            transaction_id=data["transaction_id"],
            book_id=data["book_id"],
            student_id=data["student_id"],
            issue_date=data["issue_date"],
            due_date=data["due_date"],
            return_date=data.get("return_date"),
            fine_amount=data.get("fine_amount", 0.0),
            status=data.get("status", "ISSUED")
        )

    def is_overdue(self) -> bool:
        """
        Checks if the book is past its due date and not yet returned.

        Returns:
            bool: True if book is overdue, False otherwise
        """
        if self.status == "RETURNED":
            return False    # Already returned, no overdue
        today = datetime.now().date()
        due = datetime.strptime(self.due_date, "%Y-%m-%d").date()
        return today > due

    def days_overdue(self) -> int:
        """
        Calculates how many days overdue the book is.

        Returns:
            int: Number of days overdue (0 if not overdue)
        """
        if not self.is_overdue():
            return 0
        today = datetime.now().date()
        due = datetime.strptime(self.due_date, "%Y-%m-%d").date()
        return (today - due).days

    def calculate_fine(self, fine_per_day: float = 5.0) -> float:
        """
        Calculates fine for overdue books.
        Fine = Days Overdue × Rs. 5 per day

        Args:
            fine_per_day (float): Fine amount per day (default: Rs. 5)

        Returns:
            float: Total fine amount in Rupees
        """
        days = self.days_overdue()
        return round(days * fine_per_day, 2)

    def __str__(self) -> str:
        """Example: [TXN001] Book: BK003 | Student: STU005 | Status: ISSUED"""
        return (f"[{self.transaction_id}] Book: {self.book_id} | "
                f"Student: {self.student_id} | Status: {self.status}")
