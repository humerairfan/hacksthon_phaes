# Research & Technology Decisions: Phase I Console Todo App

**Feature**: Phase I – In-Memory Python Console Todo App
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document captures all technology decisions, research findings, and rationale for Phase I of the Multi-Phase Todo Application. All decisions prioritize simplicity, spec-driven development, and alignment with the project constitution.

---

## Technology Decisions

### 1. Programming Language & Version

**Decision**: Python 3.13+

**Rationale**:
- **Modern Python features**: Pattern matching, improved type hints, better error messages
- **Standard library richness**: No external dependencies needed for Phase I
- **UV compatibility**: UV supports Python 3.13+ for environment management
- **PEP 8 compliance**: Well-established coding standards and tooling
- **Spec-Kit Plus alignment**: Python is supported by Claude Code for agentic workflows

**Alternatives Considered**:
- Python 3.11/3.12: Viable but miss latest improvements
- Other languages (Go, Rust, Node.js): Over-engineered for Phase I in-memory console app

**Constraints**: None identified

---

### 2. Package Management & Environment

**Decision**: UV (Python package manager)

**Rationale**:
- **Project requirement**: Explicitly specified in constitution and spec
- **Fast dependency resolution**: Rust-based, significantly faster than pip
- **Modern tooling**: Built for Python 3.10+
- **Virtual environment management**: Handles environment isolation cleanly

**Alternatives Considered**:
- pip + venv: Traditional but slower, manual environment management
- Poetry: More complex, not specified in requirements
- Pipenv: Deprecated in favor of modern tools

**Implementation Notes**:
- Use `uv venv` to create virtual environment
- Use `uv pip install` for dependencies (none needed in Phase I)
- Create `pyproject.toml` for project metadata

---

### 3. Data Storage

**Decision**: In-memory Python dictionary

**Rationale**:
- **Phase I constraint**: No persistence allowed
- **Simplicity**: Python dict provides O(1) lookup by ID
- **Standard library**: No external dependencies
- **Todo ID as key**: Natural mapping for CRUD operations

**Data Structure**:
```python
# Global in-memory store
todos: dict[int, dict[str, str]] = {}

# Example structure:
{
    1: {"title": "Buy groceries", "status": "pending"},
    2: {"title": "Write code", "status": "complete"}
}
```

**Alternatives Considered**:
- List of dictionaries: Requires O(n) search by ID
- Custom Todo class with list: Over-engineered for Phase I
- Dataclasses: Adds complexity without benefit for simple structure

---

### 4. Testing Framework

**Decision**: Python `unittest` (standard library)

**Rationale**:
- **No external dependencies**: Aligns with NFR-006 (standard library only)
- **Built-in**: Ships with Python, no installation needed
- **Sufficient features**: Assertions, test discovery, mocking
- **Coverage tooling**: Compatible with `coverage.py` for 80% requirement

**Alternatives Considered**:
- pytest: Excellent but requires external dependency (violates NFR-006)
- nose2: Less actively maintained
- doctest: Insufficient for comprehensive testing

**Testing Strategy**:
- Unit tests for each CRUD operation
- Edge case tests (empty input, invalid ID, etc.)
- Error handling tests
- Target: 80%+ code coverage (SC-005)

---

### 5. User Interface Pattern

**Decision**: Console menu loop with numbered options

**Rationale**:
- **User-friendly**: Clear numbered menu for non-technical users
- **Error-tolerant**: Can validate input before processing
- **Standard pattern**: Familiar console UI paradigm
- **Graceful exit**: Explicit quit option

**Menu Structure**:
```
=== Todo Application ===
1. Add todo
2. View all todos
3. Update todo
4. Delete todo
5. Mark todo as complete
6. Quit

Enter your choice (1-6):
```

**Alternatives Considered**:
- Command-line arguments (e.g., `todo add "task"`): Less interactive, harder for users
- REPL with commands: More complex parsing, steeper learning curve
- Sub-commands (like git): Over-engineered for Phase I

---

### 6. ID Generation Strategy

**Decision**: Atomic counter with sequential integers

**Rationale**:
- **Simplicity**: Single global counter variable
- **Guaranteed uniqueness**: Monotonically increasing
- **User-friendly**: Small, memorable numbers (1, 2, 3...)
- **Deterministic**: Predictable for testing

**Implementation**:
```python
next_id: int = 1

def generate_id() -> int:
    global next_id
    current_id = next_id
    next_id += 1
    return current_id
```

**Alternatives Considered**:
- UUID: Overkill, not user-friendly in console
- Random integers: Risk of collision, non-deterministic
- Timestamp-based: Can collide if operations are fast

---

### 7. Input Validation Strategy

**Decision**: Defensive validation with early returns

**Rationale**:
- **Fail fast**: Catch errors before state mutation
- **Clear messages**: User sees actionable error immediately
- **No exceptions for validation**: Use return codes or optional returns
- **Type hints**: Enable static analysis with mypy

**Validation Rules**:
- Title: Non-empty string after stripping whitespace
- ID: Integer, exists in todos dict
- Status: Enum-like validation ("pending" or "complete")
- Menu choice: Integer 1-6

**Error Handling Pattern**:
```python
def update_todo(todo_id: int, new_title: str) -> tuple[bool, str]:
    """Returns (success, message)"""
    if todo_id not in todos:
        return False, f"Todo with ID {todo_id} not found"
    if not new_title.strip():
        return False, "Title cannot be empty"
    # ... update logic
    return True, "Todo updated successfully"
```

---

### 8. Code Organization

**Decision**: Single-project structure with separation of concerns

**Structure**:
```
src/
├── main.py           # Entry point, menu loop
├── todo_manager.py   # CRUD operations (business logic)
└── display.py        # UI formatting, console output

tests/
├── test_todo_manager.py   # Business logic tests
└── test_validation.py     # Input validation tests
```

**Rationale**:
- **Modular**: Separates UI, logic, and presentation
- **Testable**: Business logic independent of console I/O
- **Simple**: No need for complex package structure in Phase I
- **Scalable**: Foundation for Phase II web extraction

**Module Responsibilities**:
- `main.py`: User interaction loop, delegates to todo_manager
- `todo_manager.py`: Pure functions for CRUD, no I/O
- `display.py`: Formatting todos for console output

---

### 9. Error Handling Philosophy

**Decision**: Graceful degradation with user-friendly messages

**Principles**:
- **Never crash**: Catch all exceptions in main loop
- **Actionable errors**: Tell user what went wrong and how to fix
- **Log to console**: Simple print statements (no logging library)
- **Return codes**: Functions return (success, message) tuples

**Error Categories**:
1. **Validation errors**: "Title cannot be empty"
2. **Not found errors**: "Todo with ID 5 not found"
3. **Invalid input**: "Please enter a number between 1 and 6"
4. **Unexpected errors**: "An error occurred: {error}. Please try again."

---

### 10. Performance Considerations

**Decision**: Accept O(1) operations, no optimization needed

**Rationale**:
- **Small scale**: Phase I targets personal use (dozens of todos)
- **Memory-bound**: No persistence, limited by RAM
- **Dict lookups**: O(1) average case for all CRUD operations
- **No premature optimization**: Spec requires <1 second (easily achieved)

**Performance Budget**:
- Add todo: <10ms
- View all: <50ms for 1000 todos
- Update/Delete/Complete: <10ms
- Memory: ~1MB for 10,000 todos (within reason)

---

## Constitution Alignment Check

| Principle | Requirement | Implementation | Status |
|-----------|-------------|----------------|--------|
| Phase-Driven Architecture | Phase I independently functional | All Phase I features self-contained, no Phase II dependencies | ✅ Pass |
| Simplicity First | Minimal in-memory logic | Python dict, standard library only, no frameworks | ✅ Pass |
| Maintainability & Clean Code | Readable, modular, documented | Separated concerns, type hints, inline comments | ✅ Pass |
| Technology Alignment | Python, UV, Claude Code, Spec-Kit Plus | All specified technologies used | ✅ Pass |
| Code Quality | PEP 8 compliance | Will validate with linter (black, flake8, mypy) | ⏳ To Verify |
| Documentation | README, inline comments | README with usage, inline for complex logic | ⏳ To Generate |
| Testing | Unit tests, 80% coverage | unittest, coverage.py | ⏳ To Implement |
| Version Control | Git, atomic commits | Git initialized, will follow commit standards | ⏳ To Execute |
| Security | Safe input handling | Validation on all inputs, no injection risks | ✅ Pass |

---

## Risks & Mitigations

### Risk 1: ID Counter Not Thread-Safe
**Impact**: Low (single-threaded console app)
**Mitigation**: Accept for Phase I; document as limitation

### Risk 2: Memory Overflow with Large Datasets
**Impact**: Low (console app, limited practical use)
**Mitigation**: Accept as Phase I constraint; document in README

### Risk 3: Unicode/Special Character Handling
**Impact**: Medium (potential console encoding issues)
**Mitigation**:
- Use UTF-8 encoding explicitly
- Test with emoji and international characters
- Fallback to ASCII representation if needed

### Risk 4: Incomplete Test Coverage
**Impact**: Medium (quality gate)
**Mitigation**:
- Write tests before implementation (TDD)
- Run coverage.py and verify 80%+ before marking complete
- Focus tests on business logic (todo_manager.py)

---

## Open Questions (All Resolved)

### Q1: Should we support multi-line todo titles?
**Decision**: No, single-line titles only
**Rationale**: Simplifies console display, sufficient for Phase I

### Q2: Should IDs be reused after deletion?
**Decision**: No, IDs are never reused
**Rationale**: Simpler implementation, avoids confusion

### Q3: Should we validate maximum title length?
**Decision**: Yes, 200 characters maximum
**Rationale**: Prevents console display issues, reasonable limit

### Q4: Should we allow empty todo list operations?
**Decision**: Yes, display "No todos found" message
**Rationale**: Better UX than error, expected state

---

## Dependencies

### Runtime Dependencies
- Python 3.13+ (interpreter)
- No external packages

### Development Dependencies
- UV (package/environment manager)
- mypy (optional, for type checking)
- black (optional, for code formatting)
- flake8 (optional, for linting)
- coverage.py (optional, for test coverage)

### Deployment
- No deployment in Phase I
- Local execution only
- No Docker, CI/CD, or cloud infrastructure

---

## Next Steps

1. ✅ Research complete
2. ⏭️ Generate `data-model.md` (Phase 1)
3. ⏭️ Generate API contracts (Phase 1)
4. ⏭️ Generate `quickstart.md` (Phase 1)
5. ⏭️ Update agent context
6. ⏭️ Generate `tasks.md` (Phase 2, via `/sp.tasks`)

---

## References

- [Python 3.13 Documentation](https://docs.python.org/3.13/)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [UV Package Manager](https://github.com/astral-sh/uv)
- [Python unittest Documentation](https://docs.python.org/3/library/unittest.html)
- Phase I Specification: `specs/phase-1-console-todo/spec.md`
- Project Constitution: `.specify/memory/constitution.md`
