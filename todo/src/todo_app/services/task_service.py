"""
Task service for the Todo application.
Handles all business logic related to tasks.
"""

from typing import List, Optional
from ..models.task import Task
from ..exceptions import TaskNotFoundError, InvalidTaskError, EmptyTaskListError


class TaskService:
    """
    Service class that handles all business logic for tasks.
    """
    
    def __init__(self):
        """Initialize the task service with an empty list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id = 1
    
    def add_task(self, description: str) -> Task:
        """
        Add a new task to the list.
        
        Args:
            description: The description of the task
            
        Returns:
            The newly created Task object
        """
        if not description or not description.strip():
            raise InvalidTaskError("Task description cannot be empty")
        
        if len(description) > 500:
            raise InvalidTaskError("Task description must be less than 500 characters")
        
        task = Task(id=self._next_id, description=description.strip(), status="Incomplete")
        self._tasks.append(task)
        self._next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the list.
        
        Returns:
            A list of all Task objects
        """
        return self._tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object with the specified ID
            
        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(f"Task with ID {task_id} not found")
    
    def update_task(self, task_id: int, new_description: str) -> Task:
        """
        Update the description of an existing task.
        
        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task
            
        Returns:
            The updated Task object
            
        Raises:
            TaskNotFoundError: If no task with the given ID exists
            InvalidTaskError: If the new description is invalid
        """
        if not new_description or not new_description.strip():
            raise InvalidTaskError("Task description cannot be empty")
        
        if len(new_description) > 500:
            raise InvalidTaskError("Task description must be less than 500 characters")
        
        for task in self._tasks:
            if task.id == task_id:
                task.description = new_description.strip()
                return task
        
        raise TaskNotFoundError(f"Task with ID {task_id} not found")
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if it didn't exist
            
        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        
        raise TaskNotFoundError(f"Task with ID {task_id} not found")
    
    def mark_task_complete(self, task_id: int) -> Task:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark as complete
            
        Returns:
            The updated Task object
            
        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task.id == task_id:
                task.status = "Complete"
                return task
        
        raise TaskNotFoundError(f"Task with ID {task_id} not found")
    
    def mark_task_incomplete(self, task_id: int) -> Task:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark as incomplete
            
        Returns:
            The updated Task object
            
        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task.id == task_id:
                task.status = "Incomplete"
                return task
        
        raise TaskNotFoundError(f"Task with ID {task_id} not found")
    
    def validate_task_id(self, task_id: int) -> bool:
        """
        Validate if a task ID exists in the current task list.
        
        Args:
            task_id: The ID to validate
            
        Returns:
            True if the ID exists, False otherwise
        """
        try:
            self.get_task_by_id(task_id)
            return True
        except TaskNotFoundError:
            return False
    
    def is_empty(self) -> bool:
        """
        Check if the task list is empty.
        
        Returns:
            True if the task list is empty, False otherwise
        """
        return len(self._tasks) == 0