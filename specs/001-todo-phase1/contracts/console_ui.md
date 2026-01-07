# Module Contract: ConsoleUI

**Module**: `ui/console_ui.py`
**Purpose**: Console interface for user interaction and menu-driven navigation
**Dependencies**: `services/todo_manager.py`, `utils/validator.py`

## Overview

ConsoleUI provides the user-facing console interface for the todo application. It displays menus, captures user input, validates input using InputValidator, calls TodoManager for business operations, and displays results or error messages.

## Class: ConsoleUI

### Responsibilities

- Display main menu with numbered options
- Capture and route user menu selections
- Prompt for and capture user input (descriptions, IDs)
- Validate input using InputValidator
- Call TodoManager methods for business operations
- Display success messages, error messages, and todo lists
- Handle application exit

### State

```python
_todo_manager: TodoManager  # Private: Business logic layer
_validator: InputValidator  # Private: Input validation layer
_running: bool              # Private: Application running state
```

### Constructor

```python
def __init__(self, todo_manager: TodoManager, validator: InputValidator) -> None:
    """
    Initialize ConsoleUI with dependencies.

    Args:
        todo_manager: TodoManager instance for business operations
        validator: InputValidator instance for input validation

    Postconditions:
        - _todo_manager set to provided instance
        - _validator set to provided instance
        - _running set to False
    """
```

## Public Methods

### run

```python
def run(self) -> None:
    """
    Start the main application loop.

    Displays welcome message, then enters menu loop until user exits.

    Postconditions:
        - Application runs until user selects exit option
        - All errors handled gracefully (no crashes)
        - Clean exit when user chooses to quit

    Side Effects:
        - Reads from stdin
        - Writes to stdout
        - Calls TodoManager methods
        - Sets _running to True, then False on exit

    Flow:
        1. Display welcome message
        2. Set _running = True
        3. While _running:
            a. Display main menu
            b. Get user choice
            c. Route to appropriate handler
            d. Display result
        4. Display goodbye message
    """
```

### _display_main_menu

```python
def _display_main_menu(self) -> None:
    """
    Display the main menu options.

    Postconditions:
        - Menu printed to stdout with numbered options

    Side Effects:
        - Writes to stdout

    Output Format:
        ===== Todo Application =====
        1. Add Todo
        2. View Todos
        3. Update Todo
        4. Delete Todo
        5. Complete Todo
        6. Exit
        ===========================
        Enter your choice (1-6):
    """
```

### _get_menu_choice

```python
def _get_menu_choice(self) -> int:
    """
    Get and validate user's menu choice.

    Returns:
        int: Valid menu choice (1-6)

    Postconditions:
        - Returns integer between 1 and 6
        - Invalid input prompts retry (no crash)

    Side Effects:
        - Reads from stdin
        - May write error messages to stdout

    Error Handling:
        - Non-numeric input: Display "Invalid choice. Please enter a number."
        - Out of range: Display "Invalid choice. Please enter 1-6."
        - Retry until valid input received
    """
```

### _handle_add_todo

```python
def _handle_add_todo(self) -> None:
    """
    Handle the add todo operation.

    Flow:
        1. Prompt for description
        2. Validate description using InputValidator
        3. If valid: Call todo_manager.add_todo()
        4. Display success message with new todo ID
        5. If invalid: Display error message

    Postconditions:
        - Valid description: New todo added, success message displayed
        - Invalid description: Error message displayed, no todo added

    Side Effects:
        - Reads from stdin
        - Writes to stdout
        - Calls todo_manager.add_todo() if valid

    Output Examples:
        Success: "Todo added successfully! ID: 1"
        Error: "Error: Description cannot be empty."
    """
```

### _handle_view_todos

```python
def _handle_view_todos(self) -> None:
    """
    Handle the view todos operation.

    Flow:
        1. Call todo_manager.get_all_todos()
        2. If empty: Display "No todos found. Add your first todo!"
        3. If not empty: Display formatted list

    Postconditions:
        - All todos displayed with ID, description, and status
        - Empty list message if no todos exist

    Side Effects:
        - Writes to stdout
        - Calls todo_manager.get_all_todos()

    Output Format:
        ===== Your Todos =====
        [✓] 1. Buy groceries
        [ ] 2. Call dentist
        [ ] 3. Read book
        ======================

        Or if empty:
        No todos found. Add your first todo!
    """
```

### _handle_update_todo

```python
def _handle_update_todo(self) -> None:
    """
    Handle the update todo operation.

    Flow:
        1. Prompt for todo ID
        2. Validate ID using InputValidator
        3. Check if todo exists using todo_manager.get_todo()
        4. If exists: Display current description
        5. Prompt for new description
        6. Validate new description using InputValidator
        7. If valid: Call todo_manager.update_todo()
        8. Display success or error message

    Postconditions:
        - Valid ID and description: Todo updated, success message displayed
        - Invalid ID: Error message displayed
        - Todo not found: Error message displayed
        - Invalid description: Error message displayed

    Side Effects:
        - Reads from stdin
        - Writes to stdout
        - Calls todo_manager.get_todo() and todo_manager.update_todo()

    Output Examples:
        Success: "Todo updated successfully!"
        Error: "Error: Todo with ID 5 not found."
        Error: "Error: Description cannot be empty."
    """
```

### _handle_delete_todo

```python
def _handle_delete_todo(self) -> None:
    """
    Handle the delete todo operation.

    Flow:
        1. Prompt for todo ID
        2. Validate ID using InputValidator
        3. Check if todo exists using todo_manager.get_todo()
        4. If exists: Display todo details
        5. Prompt for confirmation (y/n)
        6. If confirmed: Call todo_manager.delete_todo()
        7. Display success or cancellation message

    Postconditions:
        - Valid ID and confirmed: Todo deleted, success message displayed
        - Valid ID and not confirmed: Cancellation message, todo preserved
        - Invalid ID: Error message displayed
        - Todo not found: Error message displayed

    Side Effects:
        - Reads from stdin
        - Writes to stdout
        - Calls todo_manager.get_todo() and todo_manager.delete_todo()

    Output Examples:
        Success: "Todo deleted successfully!"
        Cancelled: "Deletion cancelled."
        Error: "Error: Todo with ID 5 not found."
    """
```

### _handle_complete_todo

```python
def _handle_complete_todo(self) -> None:
    """
    Handle the complete todo operation.

    Flow:
        1. Prompt for todo ID
        2. Validate ID using InputValidator
        3. Check if todo exists using todo_manager.get_todo()
        4. If exists and not completed: Call todo_manager.complete_todo()
        5. If exists and already completed: Display info message
        6. Display success or error message

    Postconditions:
        - Valid ID and not completed: Todo marked complete, success message
        - Valid ID and already completed: Info message displayed
        - Invalid ID: Error message displayed
        - Todo not found: Error message displayed

    Side Effects:
        - Reads from stdin
        - Writes to stdout
        - Calls todo_manager.get_todo() and todo_manager.complete_todo()

    Output Examples:
        Success: "Todo marked as complete!"
        Info: "Info: Todo is already marked as complete."
        Error: "Error: Todo with ID 5 not found."
    """
```

### _handle_exit

```python
def _handle_exit(self) -> None:
    """
    Handle the exit operation.

    Flow:
        1. Set _running = False to exit main loop
        2. Display goodbye message

    Postconditions:
        - _running set to False
        - Goodbye message displayed

    Side Effects:
        - Writes to stdout
        - Modifies _running state

    Output:
        "Thank you for using Todo Application. Goodbye!"
    """
```

## Private Helper Methods

### _get_input

```python
def _get_input(self, prompt: str) -> str:
    """
    Get user input with prompt.

    Args:
        prompt: The prompt to display

    Returns:
        str: User input (stripped of leading/trailing whitespace)

    Side Effects:
        - Writes prompt to stdout
        - Reads from stdin
    """
```

### _display_message

```python
def _display_message(self, message: str, message_type: str = "info") -> None:
    """
    Display a message to the user.

    Args:
        message: The message to display
        message_type: Type of message ("info", "success", "error")

    Side Effects:
        - Writes to stdout

    Format:
        - info: Plain message
        - success: "✓ {message}"
        - error: "✗ {message}"
    """
```

### _display_separator

```python
def _display_separator(self) -> None:
    """
    Display a visual separator line.

    Side Effects:
        - Writes to stdout

    Output:
        "============================="
    """
```

## Error Handling

ConsoleUI handles all errors gracefully:

1. **Invalid menu choice**: Prompt retry, no crash
2. **Invalid input format**: Display error, prompt retry
3. **Todo not found**: Display error, return to menu
4. **Validation errors**: Display error from validator, return to menu
5. **Unexpected errors**: Catch all exceptions, display generic error, return to menu

**Principle**: Never crash. Always return to main menu.

## User Experience Considerations

- **Clear prompts**: Every input has descriptive prompt
- **Immediate feedback**: Every action produces confirmation or error message
- **Visual formatting**: Use separators, checkmarks, and spacing for readability
- **Forgiving input**: Strip whitespace, accept various formats where reasonable
- **Confirmation for destructive actions**: Delete requires confirmation
- **Continuous operation**: Return to menu after each operation (no restart needed)

## Testing Considerations

ConsoleUI can be tested with mocked stdin/stdout:

```python
# Example test scenario
from io import StringIO
import sys

# Mock stdin with test input
sys.stdin = StringIO("1\nBuy milk\n6\n")

# Mock stdout to capture output
sys.stdout = StringIO()

# Run application
ui = ConsoleUI(todo_manager, validator)
ui.run()

# Verify output
output = sys.stdout.getvalue()
assert "Todo added successfully!" in output
```

## Forward Compatibility

### Phase II (Persistence)

No changes needed. TodoManager handles persistence internally.

### Phase III (Web Interface)

ConsoleUI replaced entirely with web routes. TodoManager interface remains same.

### Phase IV (Multi-User)

Add login/authentication flow before main menu:
```python
def _handle_login(self) -> int:
    """Authenticate user and return user_id."""
```

## Dependencies

**Imports**:
```python
from services.todo_manager import TodoManager
from utils.validator import InputValidator
import sys
```

**No external dependencies** - uses only Python standard library.

## Usage Example

```python
from ui.console_ui import ConsoleUI
from services.todo_manager import TodoManager
from utils.validator import InputValidator

# Initialize dependencies
todo_manager = TodoManager()
validator = InputValidator()

# Create and run UI
ui = ConsoleUI(todo_manager, validator)
ui.run()
```

## Contract Validation

Implementation must satisfy:
1. All method signatures match exactly
2. All user interactions are clear and intuitive
3. All errors handled gracefully (no crashes)
4. All input validated before business logic calls
5. All operations provide feedback to user
6. Application exits cleanly when requested
