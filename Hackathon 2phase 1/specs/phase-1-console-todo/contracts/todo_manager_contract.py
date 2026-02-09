"""
API Contract: Todo Manager Module

This file defines the function signatures and contracts for the todo_manager module.
These are the core business logic functions that perform CRUD operations.

All functions follow a consistent pattern:
- Return tuple[bool, str] for success/error status
- Pure functions (no I/O, no side effects beyond data mutation)
- Type-annotated for static analysis
- Documented with docstrings
"""

from typing import TypeAlias

# Type aliases
TodoId: TypeAlias = int
TodoDict: TypeAlias = dict[str, str]
OperationResult: TypeAlias = tuple[bool, str]
TodoList: TypeAlias = list[tuple[TodoId, TodoDict]]


def add_todo(title: str) -> OperationResult:
    """
    Add a new todo with the given title.

    Args:
        title: The todo title (will be validated)

    Returns:
        (True, "Todo added successfully with ID {id}") on success
        (False, "Title cannot be empty") if title is invalid
        (False, "Title cannot exceed 200 characters") if too long
        (False, "Title cannot contain newlines") if contains newlines

    Side Effects:
        - Generates new unique ID
        - Adds entry to global todos dict
        - Increments global next_id counter

    Example:
        >>> add_todo("Buy groceries")
        (True, "Todo added successfully with ID 1")

        >>> add_todo("")
        (False, "Title cannot be empty")
    """
    ...


def view_all_todos() -> TodoList:
    """
    Retrieve all todos in the system.

    Returns:
        List of (id, todo_dict) tuples sorted by ID ascending
        Empty list if no todos exist

    Side Effects:
        None (read-only operation)

    Example:
        >>> view_all_todos()
        [(1, {"title": "Buy groceries", "status": "pending"}),
         (2, {"title": "Write code", "status": "complete"})]

        >>> view_all_todos()  # When empty
        []
    """
    ...


def update_todo(todo_id: TodoId, new_title: str) -> OperationResult:
    """
    Update the title of an existing todo.

    Args:
        todo_id: The ID of the todo to update
        new_title: The new title (will be validated)

    Returns:
        (True, "Todo updated successfully") on success
        (False, "Todo with ID {id} not found") if ID doesn't exist
        (False, "Title cannot be empty") if new title is invalid
        (False, "Title cannot exceed 200 characters") if too long
        (False, "Title cannot contain newlines") if contains newlines

    Side Effects:
        - Modifies title in global todos dict
        - Does NOT change ID or status

    Example:
        >>> update_todo(1, "Buy groceries and cook dinner")
        (True, "Todo updated successfully")

        >>> update_todo(999, "New title")
        (False, "Todo with ID 999 not found")
    """
    ...


def delete_todo(todo_id: TodoId) -> OperationResult:
    """
    Delete a todo by its ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        (True, "Todo deleted successfully") on success
        (False, "Todo with ID {id} not found") if ID doesn't exist

    Side Effects:
        - Removes entry from global todos dict
        - ID is never reused

    Example:
        >>> delete_todo(1)
        (True, "Todo deleted successfully")

        >>> delete_todo(999)
        (False, "Todo with ID 999 not found")
    """
    ...


def mark_todo_complete(todo_id: TodoId) -> OperationResult:
    """
    Mark a todo as complete.

    Args:
        todo_id: The ID of the todo to mark complete

    Returns:
        (True, "Todo marked as complete") on success
        (False, "Todo with ID {id} not found") if ID doesn't exist

    Side Effects:
        - Changes status from "pending" to "complete"
        - Idempotent: marking already-complete todo succeeds

    Example:
        >>> mark_todo_complete(1)
        (True, "Todo marked as complete")

        >>> mark_todo_complete(999)
        (False, "Todo with ID 999 not found")
    """
    ...


def validate_title(title: str) -> OperationResult:
    """
    Validate a todo title according to business rules.

    Validation Rules:
        - Must be a string
        - Cannot be empty after stripping whitespace
        - Must be 1-200 characters (after stripping)
        - Cannot contain newlines or carriage returns

    Args:
        title: The title to validate

    Returns:
        (True, "") if valid
        (False, error_message) if invalid

    Side Effects:
        None (pure function)

    Example:
        >>> validate_title("Buy groceries")
        (True, "")

        >>> validate_title("")
        (False, "Title cannot be empty")

        >>> validate_title("a" * 201)
        (False, "Title cannot exceed 200 characters")
    """
    ...


def get_todo_by_id(todo_id: TodoId) -> tuple[bool, TodoDict | str]:
    """
    Retrieve a specific todo by its ID.

    Args:
        todo_id: The ID of the todo to retrieve

    Returns:
        (True, todo_dict) on success
        (False, "Todo with ID {id} not found") if ID doesn't exist

    Side Effects:
        None (read-only operation)

    Example:
        >>> get_todo_by_id(1)
        (True, {"title": "Buy groceries", "status": "pending"})

        >>> get_todo_by_id(999)
        (False, "Todo with ID 999 not found")
    """
    ...


def get_todos_count() -> int:
    """
    Get the total number of todos in the system.

    Returns:
        Integer count of todos (0 if none exist)

    Side Effects:
        None (read-only operation)

    Example:
        >>> get_todos_count()
        5

        >>> get_todos_count()  # When empty
        0
    """
    ...


def clear_all_todos() -> OperationResult:
    """
    Delete all todos from the system.

    WARNING: This is a destructive operation with no undo.
    Intended for testing purposes only.

    Returns:
        (True, "All todos cleared successfully")

    Side Effects:
        - Clears all entries from global todos dict
        - Resets next_id counter to 1

    Example:
        >>> clear_all_todos()
        (True, "All todos cleared successfully")
    """
    ...
