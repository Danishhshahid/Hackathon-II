"""
Todo model for Phase I Todo Application.

This module defines the Todo dataclass representing a single todo item.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Todo:
    """
    Represents a single todo item.

    Attributes:
        id: Unique positive integer identifier
        description: Text description of the task (1-500 chars)
        completed: Boolean indicating completion status
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate todo attributes after initialization."""
        if self.id <= 0:
            raise ValueError("Todo ID must be positive")
        if not self.description or not self.description.strip():
            raise ValueError("Description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Description must be 500 characters or less")
