# Quickstart Guide: Phase I Todo Application

**Version**: Phase I (In-Memory Console)
**Last Updated**: 2026-01-07

## Overview

Phase I Todo Application is a simple, console-based task management tool that runs entirely in memory. It allows you to add, view, update, delete, and complete todo items through an interactive menu interface. All data is stored in memory and is lost when the application exits.

## Prerequisites

- **Python 3.13 or higher** installed on your system
- **Terminal/Console** access (Command Prompt, PowerShell, Terminal, etc.)
- **No external dependencies** required (uses only Python standard library)

### Check Python Version

```bash
python --version
```

or

```bash
python3 --version
```

Expected output: `Python 3.13.x` or higher

## Installation

No installation required! The application uses only Python standard library.

### Get the Code

The application code will be generated in the `src/` directory after running `/sp.implement`.

## Running the Application

### Step 1: Navigate to Project Directory

```bash
cd /path/to/hackathon
```

### Step 2: Run the Application

**On Windows:**
```bash
python src/main.py
```

**On Linux/macOS:**
```bash
python3 src/main.py
```

### Step 3: Use the Application

You'll see the main menu:

```
===== Todo Application =====
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit
===========================
Enter your choice (1-6):
```

## Usage Guide

### Adding a Todo

1. Select option `1` from the main menu
2. Enter a description for your todo (1-500 characters)
3. Press Enter
4. You'll see: `Todo added successfully! ID: 1`

**Example:**
```
Enter your choice (1-6): 1
Enter todo description: Buy groceries
✓ Todo added successfully! ID: 1
```

### Viewing All Todos

1. Select option `2` from the main menu
2. All todos will be displayed with their IDs, descriptions, and completion status

**Example:**
```
Enter your choice (1-6): 2

===== Your Todos =====
[ ] 1. Buy groceries
[ ] 2. Call dentist
[✓] 3. Finish homework
======================
```

**Legend:**
- `[ ]` = Incomplete todo
- `[✓]` = Completed todo

### Updating a Todo

1. Select option `3` from the main menu
2. Enter the ID of the todo you want to update
3. Enter the new description
4. Press Enter
5. You'll see: `Todo updated successfully!`

**Example:**
```
Enter your choice (1-6): 3
Enter todo ID: 1
Current description: Buy groceries
Enter new description: Buy groceries and milk
✓ Todo updated successfully!
```

### Deleting a Todo

1. Select option `4` from the main menu
2. Enter the ID of the todo you want to delete
3. Confirm deletion by entering `y` (yes) or `n` (no)
4. If confirmed, you'll see: `Todo deleted successfully!`

**Example:**
```
Enter your choice (1-6): 4
Enter todo ID: 1
Todo: [1] Buy groceries
Confirm deletion? (y/n): y
✓ Todo deleted successfully!
```

### Completing a Todo

1. Select option `5` from the main menu
2. Enter the ID of the todo you want to mark as complete
3. Press Enter
4. You'll see: `Todo marked as complete!`

**Example:**
```
Enter your choice (1-6): 5
Enter todo ID: 2
✓ Todo marked as complete!
```

**Note:** If the todo is already completed, you'll see: `Info: Todo is already marked as complete.`

### Exiting the Application

1. Select option `6` from the main menu
2. You'll see: `Thank you for using Todo Application. Goodbye!`
3. The application will exit

**Important:** All todos are stored in memory only. When you exit, all data is lost.

## Common Scenarios

### Scenario 1: Starting Fresh

Every time you run the application, you start with an empty todo list.

```bash
python src/main.py
# Add your todos
# Use the application
# Exit when done
# All data is lost
```

### Scenario 2: Managing Daily Tasks

```
1. Run application
2. Add todos for the day:
   - "Morning standup meeting"
   - "Review pull requests"
   - "Write documentation"
3. Complete tasks as you finish them
4. View list to see progress
5. Exit when done
```

### Scenario 3: Quick Task List

```
1. Run application
2. Add several todos quickly
3. View list to see all tasks
4. Delete tasks that are no longer needed
5. Exit
```

## Error Messages and Solutions

### "Error: Description cannot be empty."

**Cause:** You tried to add or update a todo with no description.

**Solution:** Enter a description with at least one character.

### "Error: Description cannot be only whitespace."

**Cause:** You entered only spaces, tabs, or newlines.

**Solution:** Enter a description with actual text.

### "Error: Description must be 500 characters or less."

**Cause:** Your description is too long.

**Solution:** Shorten your description to 500 characters or less.

### "Error: Please enter a valid numeric ID."

**Cause:** You entered non-numeric characters when asked for a todo ID.

**Solution:** Enter only numbers (e.g., `1`, `2`, `3`).

### "Error: ID must be a positive number."

**Cause:** You entered 0 or a negative number.

**Solution:** Enter a positive number (1 or greater).

### "Error: Todo with ID X not found."

**Cause:** The todo with that ID doesn't exist (may have been deleted).

**Solution:** View all todos to see available IDs, then try again.

### "Error: Invalid choice. Please enter 1-6."

**Cause:** You entered a number outside the valid range for the menu.

**Solution:** Enter a number between 1 and 6.

## Tips and Best Practices

### Tip 1: View Before Update/Delete/Complete

Always view your todos first to see the correct IDs before performing operations.

```
1. Select "View Todos" (option 2)
2. Note the ID of the todo you want to modify
3. Select the appropriate operation
4. Enter the ID
```

### Tip 2: Use Descriptive Descriptions

Make your todo descriptions clear and actionable:

**Good:**
- "Call dentist to schedule appointment"
- "Buy milk, eggs, and bread"
- "Review PR #123 for authentication feature"

**Less Good:**
- "Call"
- "Shopping"
- "Work stuff"

### Tip 3: Complete Instead of Delete

If you finished a task, mark it as complete instead of deleting it. This way you can see what you've accomplished.

### Tip 4: Keep Descriptions Concise

While you can use up to 500 characters, shorter descriptions are easier to read in the console.

### Tip 5: No Persistence Means No Backup

Remember: All data is lost when you exit. Don't use this for important long-term task tracking in Phase I.

## Keyboard Shortcuts

**None available in Phase I.** All interaction is through menu choices and text input.

## Troubleshooting

### Application Won't Start

**Problem:** `python: command not found` or `python3: command not found`

**Solution:** Python is not installed or not in your PATH. Install Python 3.13+ and ensure it's in your system PATH.

### Application Crashes

**Problem:** Application exits unexpectedly with an error.

**Solution:** This shouldn't happen (all errors are handled gracefully). If it does:
1. Note the error message
2. Report the issue
3. Restart the application

### Can't Find src/main.py

**Problem:** `No such file or directory: src/main.py`

**Solution:** The implementation hasn't been generated yet. Run `/sp.implement` to generate the code.

### Wrong Python Version

**Problem:** Application uses features not available in your Python version.

**Solution:** Upgrade to Python 3.13 or higher.

## Limitations (Phase I)

### What Phase I Does NOT Support

- ❌ **Persistent storage** - All data lost on exit
- ❌ **File import/export** - No way to save or load todos
- ❌ **Search or filter** - Must view all todos
- ❌ **Priorities or tags** - All todos are equal
- ❌ **Due dates or reminders** - No time-based features
- ❌ **Undo/redo** - Operations are final
- ❌ **Multi-user** - Single user only
- ❌ **Web interface** - Console only
- ❌ **API access** - No programmatic access

These features are planned for future phases (Phase II-V).

## What's Next?

### Phase II: Persistence

Future version will add:
- Save todos to file
- Load todos on startup
- Data persists between sessions

### Phase III: Web Interface

Future version will add:
- Web-based UI
- Access from browser
- Same functionality, better interface

### Phase IV: Multi-User

Future version will add:
- User accounts
- Authentication
- Each user has their own todos

### Phase V: Advanced Features

Future version will add:
- Priorities and tags
- Due dates and reminders
- Search and filter
- Recurring tasks

## Getting Help

### Documentation

- **Specification**: `specs/001-todo-phase1/spec.md`
- **Architecture**: `specs/001-todo-phase1/plan.md`
- **Data Model**: `specs/001-todo-phase1/data-model.md`

### Support

For issues or questions:
1. Check this quickstart guide
2. Review the specification
3. Check error messages for guidance
4. Report issues to the development team

## Example Session

Here's a complete example session:

```
$ python src/main.py

===== Todo Application =====
Welcome! Let's manage your todos.

===== Todo Application =====
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit
===========================
Enter your choice (1-6): 1

Enter todo description: Buy groceries
✓ Todo added successfully! ID: 1

===== Todo Application =====
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit
===========================
Enter your choice (1-6): 1

Enter todo description: Call dentist
✓ Todo added successfully! ID: 2

===== Todo Application =====
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit
===========================
Enter your choice (1-6): 2

===== Your Todos =====
[ ] 1. Buy groceries
[ ] 2. Call dentist
======================

===== Todo Application =====
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit
===========================
Enter your choice (1-6): 5

Enter todo ID: 1
✓ Todo marked as complete!

===== Todo Application =====
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit
===========================
Enter your choice (1-6): 2

===== Your Todos =====
[✓] 1. Buy groceries
[ ] 2. Call dentist
======================

===== Todo Application =====
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit
===========================
Enter your choice (1-6): 6

Thank you for using Todo Application. Goodbye!
```

## Summary

Phase I Todo Application provides simple, effective task management through a console interface. While it lacks persistence and advanced features, it delivers core functionality with a clean, user-friendly experience. Perfect for quick task lists during a single work session.

**Key Takeaways:**
- ✅ Simple menu-driven interface
- ✅ Five core operations (add, view, update, delete, complete)
- ✅ Clear error messages and guidance
- ✅ No installation or dependencies required
- ⚠️ No persistence (data lost on exit)
- 🔮 Foundation for future phases with advanced features
