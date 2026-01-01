"""
Input validation functions for the Todo application.
"""


def validate_task_description(description: str) -> bool:
    """
    Validate a task description.
    
    Args:
        description: The description to validate
        
    Returns:
        True if the description is valid, False otherwise
    """
    if not description or not description.strip():
        return False
    
    if len(description) > 500:
        return False
    
    return True


def validate_task_id(task_id: str) -> bool:
    """
    Validate a task ID string (to be converted to int).
    
    Args:
        task_id: The ID string to validate
        
    Returns:
        True if the ID is valid, False otherwise
    """
    try:
        id_int = int(task_id)
        return id_int > 0
    except ValueError:
        return False