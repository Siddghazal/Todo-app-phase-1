"""
Custom exceptions for the Todo application.
"""


class TaskNotFoundError(Exception):
    """Raised when a task with a specific ID is not found."""
    pass


class InvalidTaskError(Exception):
    """Raised when a task is invalid."""
    pass


class EmptyTaskListError(Exception):
    """Raised when an operation is attempted on an empty task list."""
    pass