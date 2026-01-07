"""
Phase I Todo Application - Main Entry Point

This is an in-memory console-based todo application.
All data is lost when the application exits.
"""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from services.todo_manager import TodoManager
from utils.validator import InputValidator
from ui.console_ui import ConsoleUI


def main():
    """
    Main entry point for the todo application.

    Initializes all components and starts the console UI.
    """
    # Initialize dependencies
    todo_manager = TodoManager()
    validator = InputValidator()

    # Create and run console UI
    console_ui = ConsoleUI(todo_manager, validator)
    console_ui.run()


if __name__ == "__main__":
    main()
