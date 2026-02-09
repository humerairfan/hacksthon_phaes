# Data Model: Phase I Console Todo App

**Feature**: Phase I – In-Memory Python Console Todo App
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document defines the data structures, entities, relationships, and validation rules for Phase I of the Todo Application. The design prioritizes simplicity, using Python's native data structures without external dependencies.

---

## Core Entity: Todo

### Entity Definition

A **Todo** represents a single task with three attributes:

| Attribute | Type | Constraints | Default | Mutability |
|-----------|------|-------------|---------|------------|
| `id` | `int` | Unique, positive, auto-generated | Auto | Immutable |
| `title` | `str` | Non-empty, 1-200 chars, single-line | User-provided | Mutable |
| `status` | `str` | Enum: "pending" or "complete" | "pending" | Mutable (via mark complete) |

### Python Representation

```python
# Type alias for clarity
TodoId = int
TodoDict = dict[str, str]  # {"title": str, "status": str}

# In-memory storage
todos: dict[TodoId, TodoDict] = {}

# Example instances
todos = {
    1: {"title": "Buy groceries", "status": "pending"},
    2: {"title": "Write documentation", "status": "complete"},
    3: {"title": "Review PR", "status": "pending"}
}
```

### Design Rationale

**Why dictionary over dataclass/class?**
- Phase I simplicity: No need for methods or behavior
- JSON-ready: Easily serializable for future phases
- Standard library: No external dependencies
- Dict operations: Native CRUD support

**Why string status over enum?**
- Python `Enum` adds complexity
- Two states only: string validation is trivial
- Future-proof: Easy to extend in Phase II

---

## Attributes Specification

### Attribute: `id`

**Type**: `int`

**Purpose**: Unique identifier for each todo

**Constraints**:
- MUST be unique across all todos
- MUST be positive integer (> 0)
- MUST be auto-generated, never user-provided
- MUST be immutable once assigned
- MUST increment sequentially (1, 2, 3, ...)

**Generation Strategy**:
```python
next_id: int = 1  # Global counter

def generate_id() -> int:
    """Generate next unique ID atomically"""
    global next_id
    current_id = next_id
    next_id += 1
    return current_id
```

**Validation**:
- No validation needed (system-generated)
- Lookup validation: Check `id in todos` before operations

**Persistence Behavior**:
- IDs are NEVER reused after deletion
- Counter resets to 1 on app restart (in-memory only)

---

### Attribute: `title`

**Type**: `str`

**Purpose**: Human-readable description of the task

**Constraints**:
- MUST NOT be empty after whitespace stripping
- MUST be 1-200 characters (inclusive)
- MUST be single-line (no newlines/carriage returns)
- MAY contain Unicode characters (UTF-8)
- MAY contain special characters except newlines

**Validation Function**:
```python
def validate_title(title: str) -> tuple[bool, str]:
    """
    Validate todo title.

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
```

**Examples**:
- ✅ Valid: "Buy groceries"
- ✅ Valid: "Review PR #42 🚀"
- ✅ Valid: "Café meeting @ 3pm"
- ❌ Invalid: "" (empty)
- ❌ Invalid: "   " (whitespace only)
- ❌ Invalid: "Line 1\nLine 2" (contains newline)
- ❌ Invalid: "a" * 201 (exceeds 200 chars)

**Edge Cases**:
- Leading/trailing whitespace: Stripped before storage
- Unicode: Supported (e.g., emoji, accented characters)
- Special chars: Allowed (except newlines)

---

### Attribute: `status`

**Type**: `str` (enum-like)

**Purpose**: Track completion state of the todo

**Allowed Values**:
- `"pending"` - Todo is not yet complete (default)
- `"complete"` - Todo has been marked as done

**Constraints**:
- MUST be one of the two allowed values
- MUST default to "pending" on creation
- MUST only change via "mark complete" operation
- Cannot transition from "complete" back to "pending" (Phase I)

**Validation Function**:
```python
VALID_STATUSES = {"pending", "complete"}

def validate_status(status: str) -> tuple[bool, str]:
    """
    Validate status value.

    Returns:
        (True, "") if valid
        (False, error_message) if invalid
    """
    if status not in VALID_STATUSES:
        return False, f"Status must be one of: {', '.join(VALID_STATUSES)}"
    return True, ""
```

**State Transitions**:
```
[pending] --mark_complete--> [complete]
          <-- (not allowed) --
```

**Future Considerations** (Phase II+):
- Add "archived" status
- Add "in_progress" status
- Allow un-complete operation

---

## In-Memory Storage

### Storage Structure

**Global State**:
```python
# Primary storage: maps Todo ID to Todo data
todos: dict[int, dict[str, str]] = {}

# ID generation counter
next_id: int = 1
```

**Characteristics**:
- **Type**: Python `dict` (hash table)
- **Key**: `int` (todo ID)
- **Value**: `dict[str, str]` (todo attributes)
- **Lifetime**: Process lifetime only
- **Thread-safety**: Not required (single-threaded console app)

### Access Patterns

**Create (Add)**:
```python
todo_id = generate_id()
todos[todo_id] = {
    "title": validated_title,
    "status": "pending"
}
```

**Read (View)**:
```python
# Single todo
todo = todos.get(todo_id)  # Returns None if not found

# All todos
all_todos = [(id, data) for id, data in todos.items()]
```

**Update**:
```python
if todo_id in todos:
    todos[todo_id]["title"] = new_title
```

**Delete**:
```python
if todo_id in todos:
    del todos[todo_id]
```

**Mark Complete**:
```python
if todo_id in todos:
    todos[todo_id]["status"] = "complete"
```

### Performance Characteristics

| Operation | Time Complexity | Space Complexity |
|-----------|----------------|------------------|
| Add | O(1) | O(1) per todo |
| View by ID | O(1) | - |
| View all | O(n) | O(n) |
| Update | O(1) | - |
| Delete | O(1) | - |
| Mark complete | O(1) | - |

**Memory Footprint**:
- ~100 bytes per todo (approximate)
- 1,000 todos ≈ 100 KB
- 10,000 todos ≈ 1 MB

---

## Validation Rules Summary

### Creation Validation

When adding a new todo:
1. ✅ Title MUST pass `validate_title()`
2. ✅ ID MUST be auto-generated (not user-provided)
3. ✅ Status MUST default to "pending"

### Update Validation

When updating a todo:
1. ✅ ID MUST exist in `todos` dict
2. ✅ New title MUST pass `validate_title()`
3. ✅ ID MUST remain unchanged
4. ✅ Status MUST remain unchanged (unless via mark complete)

### Delete Validation

When deleting a todo:
1. ✅ ID MUST exist in `todos` dict

### Mark Complete Validation

When marking a todo complete:
1. ✅ ID MUST exist in `todos` dict
2. ✅ Status transitions from "pending" to "complete"
3. ℹ️ Already-complete todos can be marked complete again (idempotent)

---

## Data Integrity Constraints

### Invariants (MUST always hold)

1. **Unique IDs**: No two todos share the same ID
2. **Valid Status**: All todos have status in {"pending", "complete"}
3. **Non-empty Titles**: All todos have title with length 1-200
4. **Monotonic IDs**: `next_id` always increases, never decreases
5. **Consistent Storage**: `todos` dict never contains partial/invalid entries

### Consistency Checks

```python
def validate_data_integrity() -> list[str]:
    """
    Check data integrity constraints.
    Returns list of violations (empty if valid).
    """
    violations = []

    # Check for duplicate IDs (should be impossible with dict)
    # This check is more relevant if using a list

    # Check all todos have valid attributes
    for todo_id, todo_data in todos.items():
        if not isinstance(todo_id, int) or todo_id < 1:
            violations.append(f"Invalid ID: {todo_id}")

        if "title" not in todo_data or "status" not in todo_data:
            violations.append(f"Todo {todo_id} missing required attributes")

        is_valid_title, title_error = validate_title(todo_data.get("title", ""))
        if not is_valid_title:
            violations.append(f"Todo {todo_id}: {title_error}")

        is_valid_status, status_error = validate_status(todo_data.get("status", ""))
        if not is_valid_status:
            violations.append(f"Todo {todo_id}: {status_error}")

    return violations
```

---

## Error States & Handling

### Error Categories

**1. Not Found Errors**
- **Trigger**: Operation on non-existent ID
- **Response**: Return `(False, "Todo with ID {id} not found")`
- **Example**: Update todo ID 999 when it doesn't exist

**2. Validation Errors**
- **Trigger**: Invalid title or status
- **Response**: Return `(False, "{specific validation error}")`
- **Example**: Empty title, title too long, invalid status

**3. System Errors**
- **Trigger**: Unexpected exceptions
- **Response**: Catch and return `(False, "An error occurred: {error}")`
- **Example**: Memory allocation failure (unlikely)

### Error Response Pattern

All CRUD functions return:
```python
(success: bool, message: str)
```

- **Success**: `(True, "Operation completed successfully")`
- **Failure**: `(False, "Error description")`

This pattern:
- Avoids exceptions for expected errors
- Provides actionable feedback
- Simplifies testing

---

## Future Extensions (Phase II+)

### Potential Additions

**New Attributes**:
- `created_at: datetime` - Timestamp of creation
- `updated_at: datetime` - Last modification time
- `due_date: Optional[datetime]` - Deadline
- `priority: int` - Priority level (1-5)
- `tags: list[str]` - Categorization tags

**New Entities**:
- `User` - For multi-user support
- `Project` - Group todos into projects
- `Comment` - Add notes to todos

**Storage Evolution**:
- Phase II: SQLModel + Neon DB (persistent storage)
- Phase III: Add AI-generated metadata
- Phase IV: Distributed storage (Kubernetes)

### Migration Path

Phase I → Phase II migration:
1. Export in-memory dict to JSON
2. Import JSON into database
3. Preserve ID sequence
4. Add new attributes with defaults

---

## Appendix: Type Definitions

```python
from typing import TypeAlias

# Core types
TodoId: TypeAlias = int
TodoTitle: TypeAlias = str
TodoStatus: TypeAlias = str  # Literal["pending", "complete"] in Python 3.11+

# Composite types
TodoDict: TypeAlias = dict[str, str]  # {"title": str, "status": str}
TodoStore: TypeAlias = dict[TodoId, TodoDict]

# Result types
ValidationResult: TypeAlias = tuple[bool, str]
OperationResult: TypeAlias = tuple[bool, str]

# Global state
todos: TodoStore = {}
next_id: int = 1
```

---

## Summary

**Entity**: Todo with 3 attributes (id, title, status)
**Storage**: In-memory Python dict
**Validation**: Strict rules for title and status
**Operations**: Full CRUD with O(1) performance
**Constraints**: Immutable IDs, unique IDs, valid states
**Error Handling**: Tuple return pattern, no exceptions

This data model provides a solid foundation for Phase I while remaining extensible for future phases.
