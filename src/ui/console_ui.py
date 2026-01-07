"""
Console user interface for Phase I Todo Application.

This module provides the menu-driven console interface for user interaction.
"""

import sys
from services.todo_manager import TodoManager
from utils.validator import InputValidator


class ConsoleUI:
    """
    Console interface for todo application.

    Provides menu-driven interaction and handles user input/output.
    """

    def __init__(self, todo_manager: TodoManager, validator: InputValidator) -> None:
        """
        Initialize ConsoleUI with dependencies.

        Args:
            todo_manager: TodoManager instance for business operations
            validator: InputValidator instance for input validation
        """
        self._todo_manager = todo_manager
        self._validator = validator
        self._running = False

    def run(self) -> None:
        """
        Start the main application loop.

        Displays welcome message, then enters menu loop until user exits.
        """
        self._running = True

        # Welcome message
        print("\n" + "=" * 50)
        print("       Welcome to Todo Application!")
        print("=" * 50)
        print()

        while self._running:
            try:
                self._display_main_menu()
                choice = self._get_menu_choice()

                if choice == 1:
                    self._handle_add_todo()
                elif choice == 2:
                    self._handle_view_todos()
                elif choice == 3:
                    self._handle_update_todo()
                elif choice == 4:
                    self._handle_delete_todo()
                elif choice == 5:
                    self._handle_complete_todo()
                elif choice == 6:
                    self._handle_exit()

                print()  # Blank line between operations
            except Exception as e:
                self._display_message(f"An unexpected error occurred: {str(e)}", "error")
                print()

    def _display_main_menu(self) -> None:
        """Display the main menu options."""
        self._display_separator()
        print("         Todo Application Menu")
        self._display_separator()
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Complete Todo")
        print("6. Exit")
        self._display_separator()

    def _get_menu_choice(self) -> int:
        """
        Get and validate user's menu choice.

        Returns:
            int: Valid menu choice (1-6)
        """
        while True:
            choice_input = self._get_input("Enter your choice (1-6): ")
            is_valid, choice, error = self._validator.validate_menu_choice(choice_input, 1, 6)

            if is_valid:
                return choice
            else:
                self._display_message(error, "error")

    def _handle_add_todo(self) -> None:
        """Handle the add todo operation."""
        print("\n--- Add New Todo ---")
        description = self._get_input("Enter todo description: ")

        is_valid, sanitized_desc, error = self._validator.validate_description(description)

        if is_valid:
            todo_id = self._todo_manager.add_todo(sanitized_desc)
            self._display_message(f"Todo added successfully! ID: {todo_id}", "success")
        else:
            self._display_message(error, "error")

    def _handle_view_todos(self) -> None:
        """Handle the view todos operation."""
        print("\n--- Your Todos ---")
        todos = self._todo_manager.get_all_todos()

        if not todos:
            print("No todos found. Add your first todo!")
        else:
            self._display_separator()
            for todo in todos:
                status = "X" if todo.completed else " "
                print(f"[{status}] {todo.id}. {todo.description}")
            self._display_separator()

    def _handle_update_todo(self) -> None:
        """Handle the update todo operation."""
        print("\n--- Update Todo ---")
        id_input = self._get_input("Enter todo ID: ")

        is_valid, todo_id, error = self._validator.validate_todo_id(id_input)

        if not is_valid:
            self._display_message(error, "error")
            return

        todo = self._todo_manager.get_todo(todo_id)
        if todo is None:
            self._display_message(f"Error: Todo with ID {todo_id} not found.", "error")
            return

        print(f"Current description: {todo.description}")
        new_description = self._get_input("Enter new description: ")

        is_valid, sanitized_desc, error = self._validator.validate_description(new_description)

        if is_valid:
            success = self._todo_manager.update_todo(todo_id, sanitized_desc)
            if success:
                self._display_message("Todo updated successfully!", "success")
            else:
                self._display_message(f"Error: Todo with ID {todo_id} not found.", "error")
        else:
            self._display_message(error, "error")

    def _handle_delete_todo(self) -> None:
        """Handle the delete todo operation."""
        print("\n--- Delete Todo ---")
        id_input = self._get_input("Enter todo ID: ")

        is_valid, todo_id, error = self._validator.validate_todo_id(id_input)

        if not is_valid:
            self._display_message(error, "error")
            return

        todo = self._todo_manager.get_todo(todo_id)
        if todo is None:
            self._display_message(f"Error: Todo with ID {todo_id} not found.", "error")
            return

        status = "X" if todo.completed else " "
        print(f"Todo: [{status}] {todo.id}. {todo.description}")
        confirmation = self._get_input("Confirm deletion? (y/n): ")

        is_valid, confirmed, error = self._validator.validate_confirmation(confirmation)

        if not is_valid:
            self._display_message(error, "error")
            return

        if confirmed:
            success = self._todo_manager.delete_todo(todo_id)
            if success:
                self._display_message("Todo deleted successfully!", "success")
            else:
                self._display_message(f"Error: Todo with ID {todo_id} not found.", "error")
        else:
            self._display_message("Deletion cancelled.", "info")

    def _handle_complete_todo(self) -> None:
        """Handle the complete todo operation."""
        print("\n--- Complete Todo ---")
        id_input = self._get_input("Enter todo ID: ")

        is_valid, todo_id, error = self._validator.validate_todo_id(id_input)

        if not is_valid:
            self._display_message(error, "error")
            return

        todo = self._todo_manager.get_todo(todo_id)
        if todo is None:
            self._display_message(f"Error: Todo with ID {todo_id} not found.", "error")
            return

        if todo.completed:
            self._display_message("Info: Todo is already marked as complete.", "info")
            return

        success = self._todo_manager.complete_todo(todo_id)
        if success:
            self._display_message("Todo marked as complete!", "success")
        else:
            self._display_message(f"Error: Todo with ID {todo_id} not found.", "error")

    def _handle_exit(self) -> None:
        """Handle the exit operation."""
        self._running = False
        print("\nThank you for using Todo Application. Goodbye!")

    def _get_input(self, prompt: str) -> str:
        """
        Get user input with prompt.

        Args:
            prompt: The prompt to display

        Returns:
            str: User input (stripped of leading/trailing whitespace)
        """
        return input(prompt).strip()

    def _display_message(self, message: str, message_type: str = "info") -> None:
        """
        Display a message to the user.

        Args:
            message: The message to display
            message_type: Type of message ("info", "success", "error")
        """
        if message_type == "success":
            print(f"[OK] {message}")
        elif message_type == "error":
            print(f"[ERROR] {message}")
        else:
            print(message)

    def _display_separator(self) -> None:
        """Display a visual separator line."""
        print("=" * 50)
