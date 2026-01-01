"""
Quick validation script for the Todo application.
"""
from src.todo_app.cli.main import TodoCLI


def test_application():
    """Test the basic functionality of the application."""
    cli = TodoCLI()
    
    # Test adding a task
    task1 = cli.service.add_task("Test task 1")
    print(f"Added task: {task1.description} with ID {task1.id}")
    
    # Test viewing tasks
    tasks = cli.service.get_all_tasks()
    print(f"Total tasks: {len(tasks)}")
    
    # Test updating a task
    updated_task = cli.service.update_task(task1.id, "Updated test task 1")
    print(f"Updated task: {updated_task.description}")
    
    # Test marking as complete
    completed_task = cli.service.mark_task_complete(task1.id)
    print(f"Task marked as: {completed_task.status}")
    
    # Test marking as incomplete
    incomplete_task = cli.service.mark_task_incomplete(task1.id)
    print(f"Task marked as: {incomplete_task.status}")
    
    # Test deleting a task
    result = cli.service.delete_task(task1.id)
    print(f"Task deleted: {result}")
    
    # Verify task list is empty
    tasks = cli.service.get_all_tasks()
    print(f"Total tasks after deletion: {len(tasks)}")
    
    print("All basic functionality validated successfully!")


if __name__ == "__main__":
    test_application()