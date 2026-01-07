"""
Todo management service for Phase I Todo Application.

This module provides business logic for todo CRUD operations.
"""

from models.todo import Todo


class TodoManager:
    """
    Manages todo items in memory.

    Provides CRUD operations and maintains in-memory storage.
    """

    def __init__(self) -> None:
        """
        Initialize TodoManager with empty storage.

        Postconditions:
            - _todos is empty dictionary
            - _next_id is 1
        """
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add_todo(self, description: str) -> int:
        """
        Create a new todo with the given description.

        Args:
            description: Text description of the todo (already validated)

        Returns:
            int: The ID of the newly created todo
        """
        todo_id = self._next_id
        todo = Todo(id=todo_id, description=description, completed=False)
        self._todos[todo_id] = todo
        self._next_id += 1
        return todo_id

    def get_all_todos(self) -> list[Todo]:
        """
        Retrieve all todos sorted by ID.

        Returns:
            list[Todo]: List of all todos, sorted by ID ascending
        """
        return sorted(self._todos.values(), key=lambda t: t.id)

    def get_todo(self, todo_id: int) -> Todo | None:
        """
        Retrieve a specific todo by ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            Todo | None: The todo if found, None otherwise
        """
        return self._todos.get(todo_id)

    def update_todo(self, todo_id: int, new_description: str) -> bool:
        """
        Update the description of an existing todo.

        Args:
            todo_id: The ID of the todo to update
            new_description: The new description (already validated)

        Returns:
            bool: True if update successful, False if todo not found
        """
        todo = self._todos.get(todo_id)
        if todo is None:
            return False

        # Create new Todo instance with updated description (immutable)
        updated_todo = Todo(id=todo.id, description=new_description, completed=todo.completed)
        self._todos[todo_id] = updated_todo
        return True

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            bool: True if deletion successful, False if todo not found
        """
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False

    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            bool: True if operation successful, False if todo not found
        """
        todo = self._todos.get(todo_id)
        if todo is None:
            return False

        # Create new Todo instance with completed=True (immutable)
        completed_todo = Todo(id=todo.id, description=todo.description, completed=True)
        self._todos[todo_id] = completed_todo
        return True
