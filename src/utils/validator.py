"""
Input validation utilities for Phase I Todo Application.

This module provides centralized validation logic for all user inputs.
"""


class InputValidator:
    """
    Provides validation methods for user inputs.

    All methods are stateless and return tuples with validation results.
    """

    def __init__(self) -> None:
        """Initialize InputValidator."""
        pass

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
        """
        id_input = self.sanitize_input(id_input)

        try:
            todo_id = int(id_input)
            if todo_id <= 0:
                return (False, None, "Error: ID must be a positive number.")
            return (True, todo_id, "")
        except ValueError:
            return (False, None, "Error: Please enter a valid numeric ID.")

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
        """
        sanitized = self.sanitize_input(description)

        if not description:
            return (False, "", "Error: Description cannot be empty.")

        if not sanitized:
            return (False, "", "Error: Description cannot be only whitespace.")

        if len(sanitized) > 500:
            return (False, "", "Error: Description must be 500 characters or less.")

        return (True, sanitized, "")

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
        """
        choice_input = self.sanitize_input(choice_input)

        try:
            choice = int(choice_input)
            if choice < min_choice or choice > max_choice:
                return (False, None, f"Error: Invalid choice. Please enter {min_choice}-{max_choice}.")
            return (True, choice, "")
        except ValueError:
            return (False, None, "Error: Invalid choice. Please enter a number.")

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
        """
        confirmation = self.sanitize_input(confirmation_input).lower()

        if confirmation in ['y', 'yes']:
            return (True, True, "")
        elif confirmation in ['n', 'no']:
            return (True, False, "")
        else:
            return (False, False, "Error: Please enter 'y' for yes or 'n' for no.")

    def sanitize_input(self, raw_input: str) -> str:
        """
        Sanitize user input by stripping whitespace.

        Args:
            raw_input: Raw string input from user

        Returns:
            str: Input with leading/trailing whitespace removed
        """
        return raw_input.strip()
