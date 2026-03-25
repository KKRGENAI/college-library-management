# =============================================================
# FILE: utils.py
# PURPOSE: Utility functions for display, formatting, and input
# PROJECT: College Library Management System
# DEVELOPED BY: KKR Gen AI Innovations
# WEBSITE: https://kkrgenaiinnovations.com/
# =============================================================

import os
from datetime import datetime


# ─────────────────────────────────────────────────────────────
# ANSI COLOR CODES FOR BEAUTIFUL TERMINAL OUTPUT
# ─────────────────────────────────────────────────────────────
class Colors:
    """
    ANSI escape codes to add color to terminal text.
    Makes the output more readable and visually appealing.
    """
    RED     = '\033[91m'   # Used for errors and warnings
    GREEN   = '\033[92m'   # Used for success messages
    YELLOW  = '\033[93m'   # Used for warnings and highlights
    BLUE    = '\033[94m'   # Used for info messages
    MAGENTA = '\033[95m'   # Used for prompts
    CYAN    = '\033[96m'   # Used for menu numbers and labels
    WHITE   = '\033[97m'   # Used for regular text
    BOLD    = '\033[1m'    # Bold text
    RESET   = '\033[0m'    # Reset all formatting


# ─────────────────────────────────────────────────────────────
# SCREEN AND DISPLAY FUNCTIONS
# ─────────────────────────────────────────────────────────────

def clear_screen():
    """
    Clears the terminal screen.
    Works on both Windows (cls) and Linux/Mac (clear).
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    """
    Prints the application banner/logo at the top of the screen.
    This is shown every time the main menu loads.
    """
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║        COLLEGE LIBRARY MANAGEMENT SYSTEM  v1.0                      ║
║              Python Console Application                              ║
║                                                                      ║
╠══════════════════════════════════════════════════════════════════════╣
║  Developed by : KKR Gen AI Innovations                               ║
║  Website      : https://kkrgenaiinnovations.com/                     ║
║  Email        : info@kkrgenaiinnovations.com                         ║
║  WhatsApp     : +1 470-861-6312                                      ║
║  Tagline      : Empowering Tomorrow                                  ║
╚══════════════════════════════════════════════════════════════════════╝
{Colors.RESET}"""
    print(banner)


def print_header(title: str):
    """
    Prints a formatted section header with a title.

    Example:
        print_header("BOOK MANAGEMENT")
        Output:
        ══════════════════════════════════════════
                    BOOK MANAGEMENT
        ══════════════════════════════════════════
    """
    width = 60
    print("\n" + "═" * width)
    print(f"{Colors.BOLD}{Colors.CYAN}{title.center(width)}{Colors.RESET}")
    print("═" * width)


def print_success(message: str):
    """Prints a GREEN success message with a checkmark ✓"""
    print(f"\n{Colors.GREEN}  ✓ {message}{Colors.RESET}")


def print_error(message: str):
    """Prints a RED error message with a cross ✗"""
    print(f"\n{Colors.RED}  ✗ Error: {message}{Colors.RESET}")


def print_warning(message: str):
    """Prints a YELLOW warning message"""
    print(f"\n{Colors.YELLOW}  ⚠ Warning: {message}{Colors.RESET}")


def print_info(message: str):
    """Prints a BLUE informational message"""
    print(f"\n{Colors.BLUE}  ℹ {message}{Colors.RESET}")


# ─────────────────────────────────────────────────────────────
# TABLE DISPLAY FUNCTION
# ─────────────────────────────────────────────────────────────

def print_table(headers: list, rows: list):
    """
    Prints data in a neat table format.

    Args:
        headers (list): Column names e.g., ["ID", "Name", "Year"]
        rows    (list): List of row lists e.g., [["BK001", "Python", 2023]]

    Example Output:
        +--------+------------------+--------+
        | ID     | Name             | Year   |
        +--------+------------------+--------+
        | BK001  | Python Basics    | 2023   |
        +--------+------------------+--------+
    """
    if not rows:
        print_warning("No records found to display.")
        return

    # Step 1: Calculate maximum width for each column
    col_widths = []
    for i, header in enumerate(headers):
        max_w = len(str(header))
        for row in rows:
            if i < len(row):
                max_w = max(max_w, len(str(row[i])))
        col_widths.append(min(max_w + 2, 28))   # max column width = 28 chars

    # Step 2: Build separator line
    separator = "+" + "+".join(["-" * (w + 2) for w in col_widths]) + "+"

    # Step 3: Print header row
    print("\n" + separator)
    header_line = "|"
    for i, h in enumerate(headers):
        header_line += f" {Colors.BOLD}{str(h).ljust(col_widths[i])}{Colors.RESET} |"
    print(header_line)
    print(separator)

    # Step 4: Print each data row
    for row in rows:
        row_line = "|"
        for i, w in enumerate(col_widths):
            cell = str(row[i]) if i < len(row) else ""
            if len(cell) > w:
                cell = cell[:w - 3] + "..."   # Truncate if too long
            row_line += f" {cell.ljust(w)} |"
        print(row_line)

    # Step 5: Print footer
    print(separator)
    print(f"  {Colors.YELLOW}Total: {len(rows)} record(s){Colors.RESET}\n")


# ─────────────────────────────────────────────────────────────
# INPUT HELPER FUNCTIONS
# ─────────────────────────────────────────────────────────────

def get_input(prompt: str, required: bool = True) -> str:
    """
    Gets text input from user.

    Args:
        prompt  (str):  The question/prompt to show user
        required (bool): If True, empty input is not allowed

    Returns:
        str: The user's input text (stripped of whitespace)
    """
    while True:
        value = input(f"{Colors.CYAN}  {prompt}{Colors.RESET}").strip()
        if required and not value:
            print_error("This field cannot be empty. Please type a value.")
        else:
            return value


def get_int_input(prompt: str, min_val: int = None, max_val: int = None) -> int:
    """
    Gets a whole number (integer) input from user with range checking.

    Args:
        prompt  (str): The question to show user
        min_val (int): Smallest allowed number
        max_val (int): Largest allowed number

    Returns:
        int: A valid integer within the allowed range
    """
    while True:
        try:
            value = int(input(f"{Colors.CYAN}  {prompt}{Colors.RESET}"))
            if min_val is not None and value < min_val:
                print_error(f"Value must be at least {min_val}. Try again.")
                continue
            if max_val is not None and value > max_val:
                print_error(f"Value must be at most {max_val}. Try again.")
                continue
            return value
        except ValueError:
            print_error("Please enter a valid whole number (e.g., 1, 2, 3).")


def get_menu_choice(max_choice: int) -> int:
    """
    Gets menu selection from user (0 to max_choice).

    Args:
        max_choice (int): The highest menu option number

    Returns:
        int: The chosen menu number
    """
    return get_int_input(f"Enter your choice (0-{max_choice}): ",
                         min_val=0, max_val=max_choice)


def confirm_action(message: str) -> bool:
    """
    Asks user to confirm an action (Yes/No).

    Args:
        message (str): The confirmation question

    Returns:
        bool: True if user said yes, False otherwise
    """
    response = input(f"\n{Colors.YELLOW}  {message} (yes/no): {Colors.RESET}").strip().lower()
    return response in ['yes', 'y']


def format_date(date_str: str) -> str:
    """
    Converts YYYY-MM-DD format to a readable DD-Mon-YYYY format.

    Args:
        date_str (str): Date in "2026-03-25" format

    Returns:
        str: Date in "25-Mar-2026" format

    Example:
        format_date("2026-03-25")  →  "25-Mar-2026"
    """
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d")
        return date.strftime("%d-%b-%Y")
    except Exception:
        return date_str


def press_enter_to_continue():
    """
    Pauses the screen and waits for user to press Enter.
    Used after displaying information so user can read it.
    """
    input(f"\n{Colors.MAGENTA}  Press Enter to continue...{Colors.RESET}")
