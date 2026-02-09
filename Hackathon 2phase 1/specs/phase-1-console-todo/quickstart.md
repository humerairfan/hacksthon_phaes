# Quickstart Guide: Phase I Console Todo App

**Feature**: Phase I – In-Memory Python Console Todo App
**Date**: 2026-01-01
**Audience**: Developers, QA testers, end users

## Overview

This guide provides step-by-step instructions to set up, run, and test the Phase I Console Todo Application. Follow these instructions to get started quickly.

---

## Prerequisites

### Required Software

| Tool | Version | Purpose | Installation |
|------|---------|---------|--------------|
| Python | 3.13+ | Runtime environment | [python.org](https://www.python.org/downloads/) |
| UV | Latest | Package manager | [astral.sh/uv](https://astral.sh/uv) |
| Git | Latest | Version control | [git-scm.com](https://git-scm.com/) |

### System Requirements

- **OS**: Windows 10+, macOS 11+, or Linux (Ubuntu 20.04+)
- **RAM**: 256 MB minimum
- **Disk**: 50 MB for installation
- **Terminal**: Any console/terminal emulator

---

## Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### Step 2: Set Up Python Environment

Using UV (recommended):
```bash
# Create virtual environment
uv venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate

# On macOS/Linux:
source .venv/bin/activate
```

Using standard Python (alternative):
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate

# On macOS/Linux:
source .venv/bin/activate
```

### Step 3: Verify Installation

```bash
# Check Python version
python --version
# Should show: Python 3.13.x or higher

# Check if activation worked
which python  # macOS/Linux
where python  # Windows
# Should point to .venv/bin/python or .venv\Scripts\python.exe
```

---

## Running the Application

### Start the App

```bash
python src/main.py
```

### Expected Output

```
=====================================
Welcome to Todo Application (Phase I)
=====================================

=== Todo Application ===
1. Add todo
2. View all todos
3. Update todo
4. Delete todo
5. Mark todo as complete
6. Quit

Enter your choice (1-6):
```

---

## Usage Examples

### Example 1: Add Your First Todo

**Steps**:
1. Run the app
2. Choose option `1` (Add todo)
3. Enter title: `Buy groceries`
4. See success message

**Interaction**:
```
Enter your choice (1-6): 1
Enter todo title: Buy groceries
✓ Todo added successfully with ID 1
```

---

### Example 2: View All Todos

**Steps**:
1. Add 2-3 todos (repeat Example 1)
2. Choose option `2` (View all todos)
3. See formatted list

**Interaction**:
```
Enter your choice (1-6): 2

=== Your Todos ===
ID | Title              | Status
---|--------------------|---------
1  | Buy groceries      | pending
2  | Write documentation| pending
3  | Review PR          | pending
```

---

### Example 3: Mark Todo as Complete

**Steps**:
1. View todos to see IDs
2. Choose option `5` (Mark todo as complete)
3. Enter the ID of a todo
4. See success message

**Interaction**:
```
Enter your choice (1-6): 5
Enter todo ID: 1
✓ Todo marked as complete

Enter your choice (1-6): 2

=== Your Todos ===
ID | Title              | Status
---|--------------------|---------
1  | Buy groceries      | complete
2  | Write documentation| pending
3  | Review PR          | pending
```

---

### Example 4: Update a Todo

**Steps**:
1. View todos to see IDs
2. Choose option `3` (Update todo)
3. Enter the ID of a todo
4. Enter new title
5. See success message

**Interaction**:
```
Enter your choice (1-6): 3
Enter todo ID: 2
Enter new title: Write comprehensive documentation
✓ Todo updated successfully
```

---

### Example 5: Delete a Todo

**Steps**:
1. View todos to see IDs
2. Choose option `4` (Delete todo)
3. Enter the ID of a todo
4. See success message

**Interaction**:
```
Enter your choice (1-6): 4
Enter todo ID: 3
✓ Todo deleted successfully
```

---

### Example 6: Quit the Application

**Steps**:
1. Choose option `6` (Quit)
2. See goodbye message

**Interaction**:
```
Enter your choice (1-6): 6

=====================================
Thank you for using Todo App!
Goodbye!
=====================================
```

---

## Common Workflows

### Workflow 1: Daily Task Management

```
1. Start app
2. View all todos (option 2)
3. Add new tasks for today (option 1, repeat as needed)
4. Mark completed tasks (option 5, as you finish them)
5. Delete irrelevant tasks (option 4)
6. View final list (option 2)
7. Quit (option 6)
```

### Workflow 2: Quick Task Addition

```
1. Start app
2. Add task (option 1)
3. Quit (option 6)
```

### Workflow 3: Review and Update

```
1. Start app
2. View all (option 2)
3. Update tasks with more details (option 3, repeat)
4. Mark completed ones (option 5, repeat)
5. Quit (option 6)
```

---

## Error Handling Examples

### Error: Empty Title

```
Enter your choice (1-6): 1
Enter todo title:
✗ Title cannot be empty
```

**Solution**: Enter a non-empty title

---

### Error: Non-Existent ID

```
Enter your choice (1-6): 5
Enter todo ID: 999
✗ Todo with ID 999 not found
```

**Solution**: View all todos (option 2) to see valid IDs

---

### Error: Invalid Menu Choice

```
Enter your choice (1-6): 9
✗ Invalid choice. Please enter a number between 1 and 6.
```

**Solution**: Enter a number between 1 and 6

---

### Error: Non-Integer ID Input

```
Enter your choice (1-6): 3
Enter todo ID: abc
✗ Invalid input. Please enter a valid number.
```

**Solution**: Enter a numeric ID

---

## Testing the Application

### Manual Test Checklist

- [ ] **Test 1**: Add a todo with valid title → Success
- [ ] **Test 2**: Add a todo with empty title → Error message
- [ ] **Test 3**: View todos when list is empty → "No todos found"
- [ ] **Test 4**: View todos with 3+ items → Formatted list
- [ ] **Test 5**: Update existing todo → Success
- [ ] **Test 6**: Update non-existent ID → Error message
- [ ] **Test 7**: Delete existing todo → Success
- [ ] **Test 8**: Delete non-existent ID → Error message
- [ ] **Test 9**: Mark todo as complete → Status changes
- [ ] **Test 10**: Mark non-existent ID → Error message
- [ ] **Test 11**: Enter invalid menu choice → Error message
- [ ] **Test 12**: Quit application → Goodbye message

### Running Automated Tests

```bash
# Run all tests
python -m unittest discover -s tests -p "test_*.py"

# Run specific test file
python -m unittest tests/test_todo_manager.py

# Run with verbose output
python -m unittest discover -s tests -p "test_*.py" -v

# Run with coverage report
coverage run -m unittest discover -s tests -p "test_*.py"
coverage report
coverage html  # Generates htmlcov/index.html
```

### Expected Test Output

```
......................................
----------------------------------------------------------------------
Ran 38 tests in 0.123s

OK
```

---

## Troubleshooting

### Issue: "Python not found"

**Symptoms**: Command `python` not recognized

**Solutions**:
1. Ensure Python 3.13+ is installed
2. Check PATH environment variable
3. Try `python3` instead of `python`
4. Reinstall Python with "Add to PATH" option checked

---

### Issue: "Module not found" error

**Symptoms**: `ModuleNotFoundError: No module named 'src'`

**Solutions**:
1. Ensure you're in the project root directory
2. Activate virtual environment
3. Check that `src/` directory exists
4. Run with: `python -m src.main` instead

---

### Issue: Virtual environment not activating

**Symptoms**: `python --version` shows system Python, not venv

**Solutions**:
1. Ensure you ran the activation command
2. Check for typos in activation path
3. Try absolute path: `source /full/path/to/.venv/bin/activate`
4. On Windows, ensure execution policy allows scripts:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

---

### Issue: Unicode/Emoji display issues

**Symptoms**: Emojis or special characters appear as `?` or boxes

**Solutions**:
1. Ensure terminal supports UTF-8 encoding
2. On Windows: Use Windows Terminal (not cmd.exe)
3. Set environment variable: `export PYTHONIOENCODING=utf-8`
4. Use plain ASCII characters if issues persist

---

## Advanced Usage

### Running in Different Modes

**Interactive Mode** (default):
```bash
python src/main.py
```

**Debug Mode** (future enhancement):
```bash
PYTHONUNBUFFERED=1 python src/main.py
```

---

### Environment Variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `PYTHONIOENCODING` | `utf-8` | Character encoding for I/O |
| `PYTHONUNBUFFERED` | `0` | Disable output buffering |

---

## Data Persistence Notes

⚠️ **Important**: Phase I stores todos **in memory only**.

**Implications**:
- All todos are **lost when app exits**
- No save/load functionality
- Perfect for temporary task lists
- Data resets every time you restart

**Workaround** (manual):
If you need to save todos between sessions:
1. View all todos (option 2)
2. Take a screenshot or copy output
3. Manually re-enter when restarting

*Note: Persistent storage is planned for Phase II.*

---

## Performance Characteristics

### Expected Performance

| Operation | Expected Time | Notes |
|-----------|---------------|-------|
| Add todo | <10ms | Instant |
| View all (100 todos) | <50ms | Instant |
| Update todo | <10ms | Instant |
| Delete todo | <10ms | Instant |
| Mark complete | <10ms | Instant |
| Startup time | <100ms | Instant |

### Scalability Limits

- **Recommended**: Up to 1,000 todos
- **Maximum tested**: 10,000 todos
- **Memory usage**: ~100 bytes per todo
- **View operation**: O(n) complexity

*Note: For production use with large datasets, see Phase II+ documentation.*

---

## Next Steps

### After Completing Quickstart

1. ✅ **Familiarize yourself** with all 5 CRUD operations
2. ✅ **Test edge cases** (empty inputs, invalid IDs)
3. ✅ **Read the spec**: `specs/phase-1-console-todo/spec.md`
4. ✅ **Review architecture**: `specs/phase-1-console-todo/plan.md`
5. ✅ **Explore code**: Browse `src/` directory

### For Developers

- **Read contracts**: `specs/phase-1-console-todo/contracts/`
- **Write tests**: See `tests/` directory for examples
- **Run linter**: `black src/ tests/` (format code)
- **Type check**: `mypy src/` (static analysis)

### For Phase II Transition

- **Database migration**: Export data as JSON
- **Web UI**: Phase I logic can be reused
- **API endpoints**: Map console functions to REST endpoints

---

## Support & Feedback

### Getting Help

- **Documentation**: See `README.md` in project root
- **Architecture**: See `specs/phase-1-console-todo/plan.md`
- **Issues**: Check project issue tracker

### Providing Feedback

When reporting issues, include:
1. Python version (`python --version`)
2. Operating system
3. Steps to reproduce
4. Expected vs actual behavior
5. Error messages (if any)

---

## Summary

You should now be able to:
- ✅ Install and run the Todo application
- ✅ Perform all 5 core operations (CRUD + complete)
- ✅ Handle errors gracefully
- ✅ Run automated tests
- ✅ Troubleshoot common issues

**Quick Reference**:
```bash
# Setup
uv venv && source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Run
python src/main.py

# Test
python -m unittest discover -s tests -p "test_*.py"
```

Happy task managing! 🚀
