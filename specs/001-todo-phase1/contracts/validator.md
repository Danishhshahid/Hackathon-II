# Module Contract: InputValidator

**Module**: `utils/validator.py`
**Purpose**: Centralized input validation for all user inputs
**Dependencies**: None (pure utility class)

## Overview

InputValidator provides centralized validation logic for all user inputs in the todo application. It validates todo IDs, descriptions, and other inputs, returning clear error messages when validation fails. This ensures consistent validation across all operations and prevents invalid data from reaching the business logic layer.

## Class: InputValidator

### Responsibilities

- Validate todo IDs (numeric, positive, integer)
- Validate todo descriptions (non-empty, length constraints)
- Validate menu choices (numeric, in range)
- Validate confirmation inputs (y/n)
- Provide clear, actionable error messages
- Sanitize inputs (strip whitespace)

### State

InputValidator is stateless. All methods are pure functions that take input and return validation results.

### Constructor

```python
def __init__(self) -> None:
    """
    Initialize InputValidator.

    No state to initialize. Provided for consistency with other classes.
    """
```

## Public Methods

### validate_todo_id

```python
def validate_todo_id(self, id_input: str) -> tuple[bool, int | None, str]:
    """
    Validate a todo ID input.

    Args:
        id_input: Raw string input from user

    Returns:
        tuple[bool, int | None, str]:
            - bool: True if valid, False if invalid
            - int | None: Parsed ID if valid, None if invalid
            - str: Error message if invalid, empty string if valid

    Validation Rules:
        - Must be numeric (can be converted to int)
        - Must be positive integer (> 0)
        - Leading/trailing whitespace ignored

    Examples:
        >>> validator = InputValidator()
        >>> validator.validate_todo_id("5")
        (True, 5, "")
        >>> validator.validate_todo_id("  10  ")
        (True, 10, "")
        >>> validator.validate_todo_id("abc")
        (False, None, "Error: Please enter a valid numeric ID.")
        >>> validator.validate_todo_id("-5")
        (False, None, "Error: ID must be a positive number.")
        >>> validator.validate_todo_id("0")
        (False, None, "Error: ID must be a positive number.")
    """
```

### validate_description

```python
def validate_description(self, description: str) -> tuple[bool, str, str]:
    """
    Validate a todo description.

    Args:
        description: Raw string input from user

    Returns:
        tuple[bool, str, str]:
            - bool: True if valid, False if invalid
            - str: Sanitized description if valid, empty string if invalid
            - str: Error message if invalid, empty string if valid

    Validation Rules:
        - Cannot be empty string
        - Cannot be only whitespace
        - Must be 1-500 characters after stripping whitespace
        - Leading/trailing whitespace automatically stripped

    Examples:
        >>> validator = InputValidator()
        >>> validator.validate_description("Buy milk")
        (True, "Buy milk", "")
        >>> validator.validate_description("  Task with spaces  ")
        (True, "Task with spaces", "")
        >>> validator.validate_description("")
        (False, "", "Error: Description cannot be empty.")
        >>> validator.validate_description("   ")
        (False, "", "Error: Description cannot be only whitespace.")
        >>> validator.validate_description("x" * 501)
        (False, "", "Error: Description must be 500 characters or less.")
    """
```

### validate_menu_choice

```python
def validate_menu_choice(self, choice_input: str, min_choice: int, max_choice: int) -> tuple[bool, int | None, str]:
    """
    Validate a menu choice input.

    Args:
        choice_input: Raw string input from user
        min_choice: Minimum valid choice (inclusive)
        max_choice: Maximum valid choice (inclusive)

    Returns:
        tuple[bool, int | None, str]:
            - bool: True if valid, False if invalid
            - int | None: Parsed choice if valid, None if invalid
            - str: Error message if invalid, empty string if valid

    Validation Rules:
        - Must be numeric (can be converted to int)
        - Must be within range [min_choice, max_choice]
        - Leading/trailing whitespace ignored

    Examples:
        >>> validator = InputValidator()
        >>> validator.validate_menu_choice("3", 1, 6)
        (True, 3, "")
        >>> validator.validate_menu_choice("abc", 1, 6)
        (False, None, "Error: Invalid choice. Please enter a number.")
        >>> validator.validate_menu_choice("7", 1, 6)
        (False, None, "Error: Invalid choice. Please enter 1-6.")
    """
```

### validate_confirmation

```python
def validate_confirmation(self, confirmation_input: str) -> tuple[bool, bool, str]:
    """
    Validate a yes/no confirmation input.

    Args:
        confirmation_input: Raw string input from user

    Returns:
        tuple[bool, bool, str]:
            - bool: True if valid input, False if invalid
            - bool: True if confirmed (yes), False if not confirmed (no)
            - str: Error message if invalid, empty string if valid

    Validation Rules:
        - Accepts: y, yes, n, no (case-insensitive)
        - Leading/trailing whitespace ignored

    Examples:
        >>> validator = InputValidator()
        >>> validator.validate_confirmation("y")
        (True, True, "")
        >>> validator.validate_confirmation("YES")
        (True, True, "")
        >>> validator.validate_confirmation("n")
        (True, False, "")
        >>> validator.validate_confirmation("NO")
        (True, False, "")
        >>> validator.validate_confirmation("maybe")
        (False, False, "Error: Please enter 'y' for yes or 'n' for no.")
    """
```

### sanitize_input

```python
def sanitize_input(self, raw_input: str) -> str:
    """
    Sanitize user input by stripping whitespace.

    Args:
        raw_input: Raw string input from user

    Returns:
        str: Input with leading/trailing whitespace removed

    Note:
        This is a utility method used internally by other validation methods.
        Can also be used directly when simple sanitization is needed.

    Examples:
        >>> validator = InputValidator()
        >>> validator.sanitize_input("  hello  ")
        "hello"
        >>> validator.sanitize_input("no spaces")
        "no spaces"
    """
```

## Error Messages

All error messages follow consistent format:

**Format**: `"Error: {specific problem}. {optional guidance}"`

**Standard Messages**:
- Empty description: `"Error: Description cannot be empty."`
- Whitespace-only description: `"Error: Description cannot be only whitespace."`
- Description too long: `"Error: Description must be 500 characters or less."`
- Invalid ID format: `"Error: Please enter a valid numeric ID."`
- Negative/zero ID: `"Error: ID must be a positive number."`
- Invalid menu choice format: `"Error: Invalid choice. Please enter a number."`
- Menu choice out of range: `"Error: Invalid choice. Please enter {min}-{max}."`
- Invalid confirmation: `"Error: Please enter 'y' for yes or 'n' for no."`

**Design Principles**:
1. **Clear**: User understands what went wrong
2. **Actionable**: User knows how to fix it
3. **Consistent**: Same format across all errors
4. **Polite**: No blame, just guidance

## Return Value Pattern

All validation methods return a tuple with consistent structure:

```python
(is_valid: bool, parsed_value: T | None, error_message: str)
```

**Benefits**:
- Single method call provides all information
- No exceptions for validation failures (errors are expected)
- Easy to use in if statements: `is_valid, value, error = validator.validate_x(input)`
- Error message ready to display to user

## Usage Examples

### Example 1: Validate Todo ID

```python
validator = InputValidator()

# Get user input
id_input = input("Enter todo ID: ")

# Validate
is_valid, todo_id, error = validator.validate_todo_id(id_input)

if is_valid:
    # Use todo_id (guaranteed to be positive integer)
    todo = todo_manager.get_todo(todo_id)
else:
    # Display error message
    print(error)
```

### Example 2: Validate Description

```python
validator = InputValidator()

# Get user input
description = input("Enter description: ")

# Validate
is_valid, sanitized_desc, error = validator.validate_description(description)

if is_valid:
    # Use sanitized_desc (guaranteed to be 1-500 chars, no leading/trailing whitespace)
    todo_id = todo_manager.add_todo(sanitized_desc)
else:
    # Display error message
    print(error)
```

### Example 3: Validate Menu Choice

```python
validator = InputValidator()

# Get user input
choice_input = input("Enter your choice (1-6): ")

# Validate
is_valid, choice, error = validator.validate_menu_choice(choice_input, 1, 6)

if is_valid:
    # Use choice (guaranteed to be 1-6)
    if choice == 1:
        handle_add_todo()
    elif choice == 2:
        handle_view_todos()
    # ...
else:
    # Display error message
    print(error)
```

### Example 4: Validate Confirmation

```python
validator = InputValidator()

# Get user input
confirmation = input("Confirm deletion? (y/n): ")

# Validate
is_valid, confirmed, error = validator.validate_confirmation(confirmation)

if is_valid:
    if confirmed:
        # User confirmed
        todo_manager.delete_todo(todo_id)
    else:
        # User cancelled
        print("Deletion cancelled.")
else:
    # Display error message
    print(error)
```

## Testing Considerations

InputValidator is easy to test because it's stateless and has no dependencies:

```python
# Test valid ID
validator = InputValidator()
is_valid, todo_id, error = validator.validate_todo_id("5")
assert is_valid == True
assert todo_id == 5
assert error == ""

# Test invalid ID (non-numeric)
is_valid, todo_id, error = validator.validate_todo_id("abc")
assert is_valid == False
assert todo_id is None
assert "valid numeric ID" in error

# Test invalid ID (negative)
is_valid, todo_id, error = validator.validate_todo_id("-5")
assert is_valid == False
assert todo_id is None
assert "positive number" in error

# Test valid description
is_valid, desc, error = validator.validate_description("Buy milk")
assert is_valid == True
assert desc == "Buy milk"
assert error == ""

# Test description with whitespace
is_valid, desc, error = validator.validate_description("  Task  ")
assert is_valid == True
assert desc == "Task"  # Whitespace stripped
assert error == ""

# Test empty description
is_valid, desc, error = validator.validate_description("")
assert is_valid == False
assert desc == ""
assert "cannot be empty" in error
```

## Performance Characteristics

All validation methods are O(1) except:
- `validate_description`: O(n) where n is length of description (for length check and strip)

**Memory**: O(1) - no state maintained

## Thread Safety

InputValidator is thread-safe because it's stateless. Multiple threads can use the same instance or separate instances without issues.

## Forward Compatibility

### Phase II (Persistence)

No changes needed. Validation logic remains same.

### Phase IV (Multi-User)

Add validation methods:
```python
def validate_username(self, username: str) -> tuple[bool, str, str]:
    """Validate username format."""

def validate_password(self, password: str) -> tuple[bool, str, str]:
    """Validate password strength."""
```

### Phase V (Advanced Features)

Add validation methods:
```python
def validate_priority(self, priority_input: str) -> tuple[bool, int, str]:
    """Validate priority (0-3)."""

def validate_date(self, date_input: str) -> tuple[bool, datetime, str]:
    """Validate date format."""

def validate_tag(self, tag: str) -> tuple[bool, str, str]:
    """Validate tag format."""
```

## Dependencies

**Imports**:
```python
# No imports needed - uses only built-in Python functions
```

**No external dependencies** - uses only Python standard library.

## Design Rationale

### Why Separate Validator Class?

1. **Single Responsibility**: Validation logic separated from UI and business logic
2. **Reusability**: Same validation used across all operations
3. **Consistency**: All validation follows same patterns and error message format
4. **Testability**: Easy to test independently without UI or business logic
5. **Maintainability**: Changes to validation rules in one place

### Why Return Tuples Instead of Exceptions?

1. **Expected Errors**: Invalid input is expected, not exceptional
2. **Performance**: No exception overhead
3. **Simplicity**: Caller handles validation failure with simple if statement
4. **Error Messages**: Error message ready to display, no need to catch and format

### Why Stateless?

1. **Simplicity**: No state to manage or synchronize
2. **Thread Safety**: Naturally thread-safe
3. **Predictability**: Same input always produces same output
4. **Testability**: No setup or teardown needed

## Contract Validation

Implementation must satisfy:
1. All method signatures match exactly
2. All validation rules enforced correctly
3. All error messages match specified format
4. All return values follow tuple pattern
5. No exceptions raised for invalid input
6. Stateless (no instance variables except constants)
