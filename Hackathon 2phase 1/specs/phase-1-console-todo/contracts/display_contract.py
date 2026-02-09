"""
API Contract: Display Module

This file defines the function signatures and contracts for the display module.
These functions handle formatting and presenting data to the console user.

All functions follow a consistent pattern:
- Return formatted strings or None (for direct print operations)
- No business logic (pure presentation layer)
- Type-annotated for static analysis
- Handle empty states gracefully
"""

from typing import TypeAlias

# Type aliases
TodoId: TypeAlias = int
TodoDict: TypeAlias = dict[str, str]
TodoList: TypeAlias = list[tuple[TodoId, TodoDict]]


def display_menu() -> None:
    """
    Display the main menu options to the console.

    Prints a formatted menu with numbered options for user selection.

    Side Effects:
        - Prints to stdout

    Example Output:
        === Todo Application ===
        1. Add todo
        2. View all todos
        3. Update todo
        4. Delete todo
        5. Mark todo as complete
        6. Quit

        Enter your choice (1-6):
    """
    ...


def display_todos(todos: TodoList) -> None:
    """
    Display a formatted list of todos to the console.

    Args:
        todos: List of (id, todo_dict) tuples to display

    Side Effects:
        - Prints to stdout
        - Shows "No todos found" if list is empty
        - Formats as table with ID, Title, Status columns

    Example Output (with todos):
        === Your Todos ===
        ID | Title              | Status
        ---|--------------------|---------
        1  | Buy groceries      | pending
        2  | Write code         | complete
        3  | Review PR          | pending

    Example Output (empty):
        === Your Todos ===
        No todos found.
    """
    ...


def display_success(message: str) -> None:
    """
    Display a success message to the console.

    Args:
        message: The success message to display

    Side Effects:
        - Prints to stdout with success formatting (e.g., green color, checkmark)

    Example Output:
        ✓ Todo added successfully with ID 1
    """
    ...


def display_error(message: str) -> None:
    """
    Display an error message to the console.

    Args:
        message: The error message to display

    Side Effects:
        - Prints to stdout with error formatting (e.g., red color, X mark)

    Example Output:
        ✗ Todo with ID 999 not found
    """
    ...


def display_header(text: str) -> None:
    """
    Display a formatted header/title to the console.

    Args:
        text: The header text to display

    Side Effects:
        - Prints to stdout with header formatting (e.g., bold, underline)

    Example Output:
        === Todo Application ===
    """
    ...


def display_separator() -> None:
    """
    Display a visual separator line to the console.

    Side Effects:
        - Prints a horizontal line to stdout

    Example Output:
        ----------------------------------------
    """
    ...


def format_todo(todo_id: TodoId, todo: TodoDict) -> str:
    """
    Format a single todo as a string for display.

    Args:
        todo_id: The ID of the todo
        todo: The todo data dictionary

    Returns:
        Formatted string representation of the todo

    Side Effects:
        None (pure function)

    Example:
        >>> format_todo(1, {"title": "Buy groceries", "status": "pending"})
        "1  | Buy groceries      | pending"
    """
    ...


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a custom prompt.

    Args:
        prompt: The prompt message to display

    Returns:
        User's input as a string (stripped of whitespace)

    Side Effects:
        - Prints prompt to stdout
        - Reads from stdin

    Example:
        >>> get_user_input("Enter todo title: ")
        "Buy groceries"  # User typed this
    """
    ...


def get_integer_input(prompt: str) -> int | None:
    """
    Get integer input from the user with validation.

    Args:
        prompt: The prompt message to display

    Returns:
        Integer value if valid input
        None if user provides non-integer input

    Side Effects:
        - Prints prompt to stdout
        - Reads from stdin
        - Displays error if input is not a valid integer

    Example:
        >>> get_integer_input("Enter todo ID: ")
        5  # User typed "5"

        >>> get_integer_input("Enter todo ID: ")
        None  # User typed "abc"
    """
    ...


def confirm_action(prompt: str) -> bool:
    """
    Ask user for yes/no confirmation.

    Args:
        prompt: The confirmation prompt to display

    Returns:
        True if user confirms (y/yes)
        False if user declines (n/no) or invalid input

    Side Effects:
        - Prints prompt to stdout
        - Reads from stdin

    Example:
        >>> confirm_action("Delete this todo? (y/n): ")
        True  # User typed "y"

        >>> confirm_action("Delete this todo? (y/n): ")
        False  # User typed "n"
    """
    ...


def clear_screen() -> None:
    """
    Clear the console screen for better readability.

    Uses platform-appropriate clear command (cls for Windows, clear for Unix).

    Side Effects:
        - Clears console output

    Example:
        >>> clear_screen()
        # Console is now blank
    """
    ...
