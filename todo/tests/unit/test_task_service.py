"""
Unit tests for deleting tasks.
"""
import pytest
from src.todo_app.services.task_service import TaskService
from src.todo_app.exceptions import TaskNotFoundError


def test_delete_task():
    """Test deleting a task."""
    service = TaskService()
    task = service.add_task("Test task")
    
    result = service.delete_task(task.id)
    assert result is True
    assert len(service.get_all_tasks()) == 0


def test_delete_task_not_found():
    """Test deleting a non-existent task."""
    service = TaskService()
    
    with pytest.raises(TaskNotFoundError):
        service.delete_task(999)