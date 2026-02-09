# How to Run the Todo Application

## Quick Start

### Step 1: Open Command Prompt or PowerShell

Press `Win + R`, type `cmd` or `powershell`, and press Enter.

### Step 2: Navigate to Project Directory

```bash
cd "C:\Users\DELL\Desktop\Hackathon 2phase 1"
```

### Step 3: Run the Application

```bash
python src/main.py
```

### Step 4: Use the Application

You'll see a menu like this:

```
==================================================
Welcome to Todo Application (Phase I)
==================================================

=== Todo Application ===
1. Add todo
2. View all todos
3. Update todo
4. Delete todo
5. Mark todo as complete
6. Quit

Enter your choice (1-6):
```

## Example Usage

### Add a Todo

```
Enter your choice (1-6): 1
Enter todo title: Buy groceries
[SUCCESS] Todo added successfully with ID 1
```

### View All Todos

```
Enter your choice (1-6): 2

=== Your Todos ===
ID   | Title                            | Status
----------------------------------------------------
1    | Buy groceries                    | pending
```

### Mark Todo as Complete

```
Enter your choice (1-6): 5
Enter todo ID: 1
[SUCCESS] Todo marked as complete
```

### Update a Todo

```
Enter your choice (1-6): 3
Enter todo ID: 1
Enter new title: Buy groceries and cook dinner
[SUCCESS] Todo updated successfully
```

### Delete a Todo

```
Enter your choice (1-6): 4
Enter todo ID: 1
[SUCCESS] Todo deleted successfully
```

### Quit

```
Enter your choice (1-6): 6

==================================================
Thank you for using Todo App!
Goodbye!
==================================================
```

## Complete Test Workflow

Here's a complete workflow to test all features:

```
# 1. Start the app
python src/main.py

# 2. Add 3 todos
1 → "Buy groceries"
1 → "Write code"
1 → "Read book"

# 3. View all (should show 3 todos with IDs 1, 2, 3)
2

# 4. Mark ID 1 as complete
5 → 1

# 5. View all (ID 1 should show status "complete")
2

# 6. Update ID 2
3 → 2 → "Write Python code"

# 7. View all (ID 2 should show new title)
2

# 8. Delete ID 3
4 → 3

# 9. View all (should show only IDs 1 and 2)
2

# 10. Quit
6
```

## Troubleshooting

### "Python not found"
- Install Python 3.13+ from https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Restart Command Prompt after installation

### "No module named 'todo_manager'"
- Make sure you're in the project root directory
- Run: `cd "C:\Users\DELL\Desktop\Hackathon 2phase 1"`
- Then: `python src/main.py` (not just `python main.py`)

### Application crashes or freezes
- Press `Ctrl+C` to force quit
- Restart: `python src/main.py`

## Important Notes

⚠️ **Data is NOT saved!** When you quit (option 6), all todos are deleted. This is intentional for Phase I (in-memory only).

✅ To test again, just run `python src/main.py` and start fresh.

## All Features

- ✅ Add new todos with auto-generated IDs
- ✅ View all todos in a formatted table
- ✅ Update existing todo titles
- ✅ Delete todos by ID
- ✅ Mark todos as complete
- ✅ Input validation (empty titles, invalid IDs)
- ✅ Error messages for invalid operations

Enjoy your Todo App! 🎉
