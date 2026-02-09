"""
Todo Manager Module - Business Logic for Todo Operations

This module provides core CRUD operations for managing todos.
Data is persisted to a JSON file for permanent storage.
All functions return (success: bool, message: str) tuples for error handling.
"""

import json
import os
from typing import TypeAlias, Tuple, List

# Type aliases
TodoId: TypeAlias = int
TodoDict: TypeAlias = dict[str, str]
OperationResult: TypeAlias = Tuple[bool, str]
TodoList: TypeAlias = List[Tuple[TodoId, TodoDict]]

# File path for persistent storage
DATA_FILE = "todos_data.json"

# Global state (loaded from file)
todos: dict[TodoId, TodoDict] = {}
next_id: int = 1


def load_data() -> None:
    """Load todos from JSON file if it exists."""
    global todos, next_id

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Convert string keys back to integers
                todos = {int(k): v for k, v in data.get('todos', {}).items()}
                next_id = data.get('next_id', 1)
        except Exception as e:
            # If file is corrupted, start fresh
            print(f"[WARNING] Could not load data: {e}. Starting fresh.")
            todos = {}
            next_id = 1
    else:
        # First time - no data file exists yet
        todos = {}
        next_id = 1


def save_data() -> None:
    """Save todos to JSON file."""
    try:
        data = {
            'todos': {str(k): v for k, v in todos.items()},  # Convert int keys to strings for JSON
            'next_id': next_id
        }
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARNING] Could not save data: {e}")


def generate_id() -> TodoId:
    """Generate next unique ID atomically."""
    global next_id
    current_id = next_id
    next_id += 1
    return current_id


def validate_title(title: str) -> OperationResult:
    """
    Validate todo title according to business rules.

    Rules:
    - Must be a string
    - Cannot be empty after stripping whitespace
    - Must be 1-200 characters (after stripping)
    - Cannot contain newlines or carriage returns

    Returns:
        (True, "") if valid
        (False, error_message) if invalid
    """
    if not isinstance(title, str):
        return False, "Title must be a string"

    cleaned = title.strip()

    if not cleaned:
        return False, "Title cannot be empty"

    if len(cleaned) > 200:
        return False, "Title cannot exceed 200 characters"

    if '\n' in cleaned or '\r' in cleaned:
        return False, "Title cannot contain newlines"

    return True, ""


def add_todo(title: str) -> OperationResult:
    """
    Add a new todo with the given title.

    Args:
        title: The todo title (will be validated)

    Returns:
        (True, "Todo added successfully with ID {id}") on success
        (False, error_message) if validation fails
    """
    # Validate title
    is_valid, error_msg = validate_title(title)
    if not is_valid:
        return False, error_msg

    # Generate ID and create todo
    todo_id = generate_id()
    todos[todo_id] = {
        "title": title.strip(),
        "status": "pending"
    }

    # Save to file
    save_data()

    return True, f"Todo added successfully with ID {todo_id}"


def view_all_todos() -> TodoList:
    """
    Retrieve all todos in the system.

    Returns:
        List of (id, todo_dict) tuples sorted by ID ascending
        Empty list if no todos exist
    """
    return sorted(todos.items(), key=lambda x: x[0])


def update_todo(todo_id: TodoId, new_title: str) -> OperationResult:
    """
    Update the title of an existing todo.

    Args:
        todo_id: The ID of the todo to update
        new_title: The new title (will be validated)

    Returns:
        (True, "Todo updated successfully") on success
        (False, error_message) if ID doesn't exist or title invalid
    """
    # Check if todo exists
    if todo_id not in todos:
        return False, f"Todo with ID {todo_id} not found"

    # Validate new title
    is_valid, error_msg = validate_title(new_title)
    if not is_valid:
        return False, error_msg

    # Update title (preserve status)
    todos[todo_id]["title"] = new_title.strip()

    # Save to file
    save_data()

    return True, "Todo updated successfully"


def delete_todo(todo_id: TodoId) -> OperationResult:
    """
    Delete a todo by its ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        (True, "Todo deleted successfully") on success
        (False, "Todo with ID {id} not found") if ID doesn't exist
    """
    if todo_id not in todos:
        return False, f"Todo with ID {todo_id} not found"

    del todos[todo_id]

    # Save to file
    save_data()

    return True, "Todo deleted successfully"


def mark_todo_complete(todo_id: TodoId) -> OperationResult:
    """
    Mark a todo as complete.

    Args:
        todo_id: The ID of the todo to mark complete

    Returns:
        (True, "Todo marked as complete") on success
        (False, "Todo with ID {id} not found") if ID doesn't exist
    """
    if todo_id not in todos:
        return False, f"Todo with ID {todo_id} not found"

    todos[todo_id]["status"] = "complete"

    # Save to file
    save_data()

    return True, "Todo marked as complete"


def get_todos_count() -> int:
    """Get the total number of todos in the system."""
    return len(todos)


def clear_all_todos() -> OperationResult:
    """
    Delete all todos from the system (for testing purposes).

    WARNING: This is a destructive operation with no undo.
    """
    global next_id
    todos.clear()
    next_id = 1
    return True, "All todos cleared successfully"
