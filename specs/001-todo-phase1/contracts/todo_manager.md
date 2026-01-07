# Module Contract: TodoManager

**Module**: `services/todo_manager.py`
**Purpose**: Business logic for todo CRUD operations and in-memory storage management
**Dependencies**: `models/todo.py`

## Overview

TodoManager is the core business logic layer that manages todo items in memory. It provides a clean interface for creating, reading, updating, deleting, and completing todos. All operations are deterministic and maintain data integrity.

## Class: TodoManager

### Responsibilities

- Maintain in-memory storage of todos (dictionary)
- Generate unique auto-incrementing IDs
- Perform CRUD operations on todos
- Validate business logic constraints (todo exists, etc.)
- Return appropriate success/failure indicators

### State

```python
_todos: dict[int, Todo]  # Private: In-memory storage
_next_id: int            # Private: Next available ID
```

### Constructor

```python
def __init__(self) -> None:
    """
    Initialize TodoManager with empty storage.

    Postconditions:
        - _todos is empty dictionary
        - _next_id is 1
    """
```

## Public Methods

### add_todo

```python
def add_todo(self, description: str) -> int:
    """
    Create a new todo with the given description.

    Args:
        description: Text description of the todo (already validated)

    Returns:
        int: The ID of the newly created todo

    Preconditions:
        - description is non-empty and validated by InputValidator

    Postconditions:
        - New todo added to _todos with unique ID
        - _next_id incremented
        - Todo has completed=False

    Side Effects:
        - Modifies _todos dictionary
        - Increments _next_id

    Example:
        >>> manager = TodoManager()
        >>> todo_id = manager.add_todo("Buy milk")
        >>> todo_id
        1
    """
```

### get_all_todos

```python
def get_all_todos(self) -> list[Todo]:
    """
    Retrieve all todos sorted by ID.

    Returns:
        list[Todo]: List of all todos, sorted by ID ascending

    Postconditions:
        - Returns empty list if no todos exist
        - Returns todos sorted by ID (1, 2, 3, ...)
        - Original storage not modified

    Side Effects:
        - None (read-only operation)

    Example:
        >>> manager = TodoManager()
        >>> manager.add_todo("Task 1")
        >>> manager.add_todo("Task 2")
        >>> todos = manager.get_all_todos()
        >>> len(todos)
        2
    """
```

### get_todo

```python
def get_todo(self, todo_id: int) -> Todo | None:
    """
    Retrieve a specific todo by ID.

    Args:
        todo_id: The ID of the todo to retrieve

    Returns:
        Todo | None: The todo if found, None otherwise

    Preconditions:
        - todo_id is positive integer (validated by InputValidator)

    Postconditions:
        - Returns Todo object if ID exists
        - Returns None if ID does not exist
        - Original storage not modified

    Side Effects:
        - None (read-only operation)

    Example:
        >>> manager = TodoManager()
        >>> todo_id = manager.add_todo("Task")
        >>> todo = manager.get_todo(todo_id)
        >>> todo.description
        'Task'
        >>> manager.get_todo(999)
        None
    """
```

### update_todo

```python
def update_todo(self, todo_id: int, new_description: str) -> bool:
    """
    Update the description of an existing todo.

    Args:
        todo_id: The ID of the todo to update
        new_description: The new description (already validated)

    Returns:
        bool: True if update successful, False if todo not found

    Preconditions:
        - todo_id is positive integer (validated by InputValidator)
        - new_description is non-empty and validated by InputValidator

    Postconditions:
        - If todo exists: description updated, ID and completed status preserved
        - If todo not found: storage unchanged, returns False

    Side Effects:
        - Modifies _todos dictionary (replaces Todo object with new instance)

    Example:
        >>> manager = TodoManager()
        >>> todo_id = manager.add_todo("Buy milk")
        >>> manager.update_todo(todo_id, "Buy milk and eggs")
        True
        >>> manager.update_todo(999, "Invalid")
        False
    """
```

### delete_todo

```python
def delete_todo(self, todo_id: int) -> bool:
    """
    Delete a todo by ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        bool: True if deletion successful, False if todo not found

    Preconditions:
        - todo_id is positive integer (validated by InputValidator)

    Postconditions:
        - If todo exists: removed from storage, ID never reused
        - If todo not found: storage unchanged, returns False

    Side Effects:
        - Modifies _todos dictionary (removes entry)
        - Does NOT decrement _next_id (IDs never reused)

    Example:
        >>> manager = TodoManager()
        >>> todo_id = manager.add_todo("Task")
        >>> manager.delete_todo(todo_id)
        True
        >>> manager.delete_todo(todo_id)  # Already deleted
        False
    """
```

### complete_todo

```python
def complete_todo(self, todo_id: int) -> bool:
    """
    Mark a todo as complete.

    Args:
        todo_id: The ID of the todo to mark complete

    Returns:
        bool: True if operation successful, False if todo not found

    Preconditions:
        - todo_id is positive integer (validated by InputValidator)

    Postconditions:
        - If todo exists: completed set to True, ID and description preserved
        - If todo not found: storage unchanged, returns False
        - Idempotent: marking completed todo as complete returns True

    Side Effects:
        - Modifies _todos dictionary (replaces Todo object with new instance)

    Example:
        >>> manager = TodoManager()
        >>> todo_id = manager.add_todo("Task")
        >>> manager.complete_todo(todo_id)
        True
        >>> manager.complete_todo(todo_id)  # Already complete
        True
        >>> manager.complete_todo(999)
        False
    """
```

## Error Handling

TodoManager does NOT raise exceptions for business logic errors (todo not found). Instead, it returns False to indicate failure. The UI layer is responsible for displaying appropriate error messages.

**Rationale**: Separation of concerns. Business logic layer indicates success/failure; UI layer handles user communication.

## Thread Safety

TodoManager is NOT thread-safe. Phase I is single-threaded, so no synchronization is needed.

**Future Consideration**: Phase IV (multi-user) may require thread-safe operations or database transactions.

## Testing Considerations

TodoManager can be tested independently of UI:

```python
# Example test scenario
manager = TodoManager()

# Test add
id1 = manager.add_todo("Task 1")
assert id1 == 1

# Test get
todo = manager.get_todo(id1)
assert todo.description == "Task 1"
assert todo.completed == False

# Test update
success = manager.update_todo(id1, "Updated Task 1")
assert success == True
todo = manager.get_todo(id1)
assert todo.description == "Updated Task 1"

# Test complete
success = manager.complete_todo(id1)
assert success == True
todo = manager.get_todo(id1)
assert todo.completed == True

# Test delete
success = manager.delete_todo(id1)
assert success == True
todo = manager.get_todo(id1)
assert todo is None
```

## Performance Characteristics

- **add_todo**: O(1) - dictionary insert
- **get_all_todos**: O(n log n) - sorting by ID
- **get_todo**: O(1) - dictionary lookup
- **update_todo**: O(1) - dictionary lookup and replace
- **delete_todo**: O(1) - dictionary delete
- **complete_todo**: O(1) - dictionary lookup and replace

**Memory**: O(n) where n is number of todos

## Forward Compatibility

### Phase II (Persistence)

Add methods:
```python
def save_to_file(self, filepath: str) -> None:
    """Save todos to file."""

def load_from_file(self, filepath: str) -> None:
    """Load todos from file."""
```

### Phase IV (Multi-User)

Modify methods to accept user_id:
```python
def add_todo(self, user_id: int, description: str) -> int:
    """Create todo for specific user."""

def get_all_todos(self, user_id: int) -> list[Todo]:
    """Get todos for specific user."""
```

### Phase V (Advanced Features)

Add filtering methods:
```python
def get_todos_by_tag(self, tag: str) -> list[Todo]:
    """Get todos with specific tag."""

def search_todos(self, query: str) -> list[Todo]:
    """Search todos by description."""
```

## Dependencies

**Imports**:
```python
from models.todo import Todo
```

**No external dependencies** - uses only Python standard library.

## Usage Example

```python
from services.todo_manager import TodoManager

# Initialize
manager = TodoManager()

# Add todos
id1 = manager.add_todo("Buy groceries")
id2 = manager.add_todo("Call dentist")

# View all
todos = manager.get_all_todos()
for todo in todos:
    status = "✓" if todo.completed else " "
    print(f"[{status}] {todo.id}. {todo.description}")

# Complete a todo
manager.complete_todo(id1)

# Update a todo
manager.update_todo(id2, "Call dentist at 2pm")

# Delete a todo
manager.delete_todo(id1)
```

## Contract Validation

Implementation must satisfy:
1. All method signatures match exactly
2. All preconditions are assumed (validated by caller)
3. All postconditions are guaranteed
4. All side effects are documented and intentional
5. Return types match specifications
6. No exceptions raised for business logic errors
