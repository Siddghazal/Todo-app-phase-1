"""
Unit tests for displaying tasks in CLI.
"""
import io
import sys
from unittest import mock
from src.todo_app.models.task import Task
from src.todo_app.services.task_service import TaskService
from src.todo_app.cli.main import TodoCLI


def test_display_empty_task_list(capsys):
    """Test displaying an empty task list."""
    cli = TodoCLI()
    
    cli.handle_view_tasks()
    captured = capsys.readouterr()
    
    assert "No tasks in the list" in captured.out


def test_display_task_list(capsys):
    """Test displaying a task list with tasks."""
    cli = TodoCLI()
    
    # Add some tasks
    cli.service.add_task("Task 1")
    cli.service.add_task("Task 2")
    
    cli.handle_view_tasks()
    captured = capsys.readouterr()
    
    output = captured.out
    assert "Task 1" in output
    assert "Task 2" in output
    assert "Incomplete" in output or "○" in output