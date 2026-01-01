# Data Model: Console Todo Application

## Task Entity

The Task entity represents a single todo item in the application.

### Attributes

- **id**: Unique identifier for the task (integer)
  - Auto-generated when the task is created
  - Sequential numbering starting from 1
  - Used for all operations that target a specific task

- **description**: Text description of the task (string)
  - Required field, cannot be empty
  - Maximum length: 500 characters
  - User-provided text describing what needs to be done

- **status**: Completion status of the task (string/enum)
  - Values: "Incomplete" or "Complete"
  - Default value: "Incomplete" when task is created
  - Can be toggled between the two states

### Validation Rules

1. **ID Validation**:
   - Must be a positive integer
   - Must be unique within the task list
   - Automatically assigned when task is created

2. **Description Validation**:
   - Cannot be empty or contain only whitespace
   - Must be less than 500 characters
   - Should not contain control characters that might interfere with display

3. **Status Validation**:
   - Must be one of the allowed values: "Complete", "Incomplete"
   - Case-insensitive comparison for user input
   - Default to "Incomplete" if not specified

### State Transitions

- **New Task**: When created → status = "Incomplete"
- **Mark Complete**: When user marks incomplete task as complete → status = "Complete"
- **Mark Incomplete**: When user marks complete task as incomplete → status = "Incomplete"

### Relationships

- The Task entity exists independently (no relationships to other entities in this simple application)
- Tasks are managed as a collection within the application's in-memory storage

## In-Memory Data Structure

### Task Storage

Tasks will be stored in a Python list, where each element is a dictionary or Task object containing the task attributes.

```python
tasks = [
    {
        "id": 1,
        "description": "Buy groceries",
        "status": "Incomplete"
    },
    {
        "id": 2,
        "description": "Walk the dog",
        "status": "Complete"
    }
]
```

### ID Generation

- A simple counter will track the next available ID
- The counter starts at 1 and increments with each new task
- IDs are never reused, even if tasks are deleted