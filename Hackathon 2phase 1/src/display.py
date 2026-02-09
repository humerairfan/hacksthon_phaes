"""
Display Module - Presentation Layer for Console UI

This module handles all formatting and display operations for the console interface.
"""

from typing import TypeAlias, List, Tuple, Optional

# Type aliases
TodoId: TypeAlias = int
TodoDict: TypeAlias = dict[str, str]
TodoList: TypeAlias = List[Tuple[TodoId, TodoDict]]


def display_menu() -> None:
    """Display the main menu options to the console."""
    print("\n=== Todo Application ===")
    print("1. Add todo")
    print("2. View all todos")
    print("3. Update todo")
    print("4. Delete todo")
    print("5. Mark todo as complete")
    print("6. Quit")
    print()


def display_header(text: str) -> None:
    """Display a formatted header/title to the console."""
    print(f"\n=== {text} ===")


def display_separator() -> None:
    """Display a visual separator line to the console."""
    print("-" * 50)


def display_success(message: str) -> None:
    """Display a success message to the console."""
    print(f"[SUCCESS] {message}")


def display_error(message: str) -> None:
    """Display an error message to the console."""
    print(f"[ERROR] {message}")


def format_todo(todo_id: TodoId, todo: TodoDict) -> str:
    """
    Format a single todo as a string for display.

    Args:
        todo_id: The ID of the todo
        todo: The todo data dictionary

    Returns:
        Formatted string representation of the todo
    """
    title = todo.get("title", "")
    status = todo.get("status", "")

    # Truncate long titles for display
    display_title = title if len(title) <= 30 else title[:27] + "..."

    return f"{todo_id:<4} | {display_title:<32} | {status:<10}"


def display_todos(todos_list: TodoList) -> None:
    """
    Display a formatted list of todos to the console.

    Args:
        todos_list: List of (id, todo_dict) tuples to display
    """
    display_header("Your Todos")

    if not todos_list:
        print("No todos found.")
        return

    # Display header row
    print(f"{'ID':<4} | {'Title':<32} | {'Status':<10}")
    print("-" * 52)

    # Display each todo
    for todo_id, todo in todos_list:
        print(format_todo(todo_id, todo))


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a custom prompt.

    Args:
        prompt: The prompt message to display

    Returns:
        User's input as a string (stripped of whitespace)
    """
    return input(prompt).strip()


def get_integer_input(prompt: str) -> Optional[int]:
    """
    Get integer input from the user with validation.

    Args:
        prompt: The prompt message to display

    Returns:
        Integer value if valid input
        None if user provides non-integer input
    """
    try:
        value = int(get_user_input(prompt))
        return value
    except ValueError:
        display_error("Invalid input. Please enter a valid number.")
        return None


def display_welcome() -> None:
    """Display welcome message and app information."""
    print("=" * 50)
    print("Welcome to Todo Application (Phase I)")
    print("=" * 50)


def display_goodbye() -> None:
    """Display goodbye message when user quits."""
    print("\n" + "=" * 50)
    print("Thank you for using Todo App!")
    print("Goodbye!")
    print("=" * 50)
