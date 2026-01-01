"""
Integration tests for CLI functionality.
"""
import io
import sys
from unittest import mock
from src.todo_app.cli.main import TodoCLI


def test_add_and_view_task():
    """Test adding a task and then viewing it."""
    cli = TodoCLI()
    
    # Add a task
    cli.service.add_task("Test task")
    
    # Capture the output when viewing tasks
    captured_output = []
    original_stdout = sys.stdout
    
    # Mock print function to capture output
    def mock_print(*args, **kwargs):
        captured_output.append(" ".join(map(str, args)))
    
    # Replace print temporarily
    import builtins
    original_print = builtins.print
    builtins.print = mock_print
    
    try:
        cli.handle_view_tasks()
    finally:
        # Restore original print
        builtins.print = original_print
    
    # Check that the task appears in the output
    output_str = " ".join(captured_output)
    assert "Test task" in output_str


def test_add_update_and_view_task():
    """Test adding, updating, and viewing a task."""
    cli = TodoCLI()
    
    # Add a task
    task = cli.service.add_task("Original task")
    
    # Update the task
    cli.service.update_task(task.id, "Updated task")
    
    # Verify the task was updated
    updated_task = cli.service.get_task_by_id(task.id)
    assert updated_task.description == "Updated task"


def test_add_mark_complete_and_view_task():
    """Test adding, marking complete, and viewing a task."""
    cli = TodoCLI()
    
    # Add a task
    task = cli.service.add_task("Test task")
    
    # Mark the task as complete
    cli.service.mark_task_complete(task.id)
    
    # Verify the task is marked as complete
    completed_task = cli.service.get_task_by_id(task.id)
    assert completed_task.status == "Complete"


def test_add_delete_task():
    """Test adding and then deleting a task."""
    cli = TodoCLI()
    
    # Add a task
    task = cli.service.add_task("Test task")
    
    # Delete the task
    result = cli.service.delete_task(task.id)
    
    # Verify the task was deleted
    assert result is True
    assert cli.service.is_empty() is True