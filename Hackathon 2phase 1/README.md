1
# Phase I – In-Memory Python Console Todo App

A command-line Todo application built using spec-driven development with Python 3.13+.

## Features

- ✅ **Add todos** - Create new tasks with auto-generated IDs
- ✅ **View all todos** - See all tasks with ID, title, and status
- ✅ **Update todos** - Modify existing task titles
- ✅ **Delete todos** - Remove completed or irrelevant tasks
- ✅ **Mark complete** - Track progress by marking tasks done
- ✅ **In-memory storage** - Simple, fast, no database required

## Quick Start

### Prerequisites

- Python 3.13+ installed
- Terminal/Command Prompt access

### Installation

1. **Clone or download this repository**

2. **Navigate to the project directory**:
   ```bash
   cd "C:\Users\DELL\Desktop\Hackathon 2phase 1"
   ```

3. **Run the application**:
   ```bash
   python src/main.py
   ```

### Usage

Once the application starts, you'll see this menu:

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

#### Example Workflow

**1. Add a todo:**
```
Enter your choice (1-6): 1
Enter todo title: Buy groceries
✓ Todo added successfully with ID 1
```

**2. View all todos:**
```
Enter your choice (1-6): 2

=== Your Todos ===
ID   | Title                            | Status
----------------------------------------------------
1    | Buy groceries                    | pending
```

**3. Mark todo as complete:**
```
Enter your choice (1-6): 5
Enter todo ID: 1
✓ Todo marked as complete
```

**4. Update a todo:**
```
Enter your choice (1-6): 3
Enter todo ID: 1
Enter new title: Buy groceries and cook dinner
✓ Todo updated successfully
```

**5. Delete a todo:**
```
Enter your choice (1-6): 4
Enter todo ID: 1
✓ Todo deleted successfully
```

**6. Quit:**
```
Enter your choice (1-6): 6

==================================================
Thank you for using Todo App!
Goodbye!
==================================================
```

## Project Structure

```
.
├── src/
│   ├── main.py           # Entry point, menu loop
│   ├── todo_manager.py   # Business logic (CRUD operations)
│   └── display.py        # UI layer (console formatting)
├── tests/                # Unit tests (to be added)
├── specs/                # Design documents
│   └── phase-1-console-todo/
│       ├── spec.md       # Feature specification
│       ├── plan.md       # Implementation plan
│       ├── tasks.md      # Task breakdown
│       └── ...
└── README.md             # This file
```

## Architecture

**Three-Module Design:**

1. **todo_manager.py** - Business Logic
   - In-memory storage (Python dict)
   - CRUD operations
   - Input validation
   - No I/O operations

2. **display.py** - Presentation Layer
   - Console formatting
   - User input handling
   - Success/error messages
   - No business logic

3. **main.py** - Orchestration
   - Menu loop
   - Route user choices
   - Coordinate todo_manager and display
   - Error handling

## Key Design Decisions

- **Storage**: Python dictionary for O(1) CRUD operations
- **IDs**: Sequential auto-increment (1, 2, 3...)
- **Error Handling**: Tuple return pattern `(success, message)`
- **UI**: Numbered menu for user-friendliness
- **Validation**: Title must be 1-200 chars, no newlines

## Important Notes

⚠️ **Data Persistence**: This is an in-memory application. All todos are **lost when you quit**. This is intentional for Phase I.

✅ **Future Phases**:
- Phase II: Web interface with database persistence
- Phase III: AI-powered chatbot integration
- Phase IV: Kubernetes deployment
- Phase V: Cloud-native with event streaming

## Development

### Tech Stack

- **Language**: Python 3.13+
- **Dependencies**: None (standard library only)
- **Testing**: unittest (to be added)
- **Style**: PEP 8 compliant

### Running Tests (Coming Soon)

```bash
python -m unittest discover -s tests
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint
flake8 src/ tests/

# Type check
mypy src/
```

## Troubleshooting

### "Python not found"
- Ensure Python 3.13+ is installed
- Check PATH environment variable
- Try `python3` instead of `python`

### "ModuleNotFoundError"
- Ensure you're in the project root directory
- Run from: `C:\Users\DELL\Desktop\Hackathon 2phase 1`
- Use: `python src/main.py` (not `python main.py`)

### Application not responding
- Press `Ctrl+C` to force quit
- Restart the application

## Success Criteria (Phase I)

- ✅ All 5 operations work correctly (add, view, update, delete, complete)
- ✅ Graceful error handling
- ✅ Clean, modular code
- ✅ PEP 8 compliant
- ⏳ 80%+ test coverage (pending)
- ✅ Cross-platform (Windows, macOS, Linux)

## Contributing

This project follows **Spec-Driven Development (SDD)**:
1. Spec → Plan → Tasks → Implementation
2. TDD approach (tests first)
3. User story-based organization
4. Each phase independently functional

See `specs/phase-1-console-todo/` for detailed design documents.

## License

MIT License - Educational project for demonstrating SDD methodology.

## Support

For questions or issues, refer to:
- Specification: `specs/phase-1-console-todo/spec.md`
- Implementation Plan: `specs/phase-1-console-todo/plan.md`
- Task Breakdown: `specs/phase-1-console-todo/tasks.md`

---

**Version**: 1.0.0 (Phase I)
**Status**: ✅ Implemented
**Next Steps**: Add tests, then proceed to Phase II
