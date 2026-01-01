"""
Task data model for the Todo application.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item in the application.
    
    Attributes:
        id: Unique identifier for the task (integer)
        description: Text description of the task (string)
        status: Completion status of the task (string/enum)
    """
    id: int
    description: str
    status: str = "Incomplete"
    
    def __post_init__(self):
        """Validate the task attributes after initialization."""
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
        
        if len(self.description) > 500:
            raise ValueError("Task description must be less than 500 characters")
        
        if self.status not in ["Complete", "Incomplete"]:
            raise ValueError("Task status must be either 'Complete' or 'Incomplete'")