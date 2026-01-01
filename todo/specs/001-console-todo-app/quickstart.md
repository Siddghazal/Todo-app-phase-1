# Quickstart Guide: Console Todo Application

## Running the Application

1. Make sure you have Python 3.8+ installed on your system
2. Navigate to the project root directory
3. Run the application:
   ```bash
   python -m src.todo_app.cli.main
   ```
   
   Or if you have the package installed in development mode:
   ```bash
   python -c "from src.todo_app.cli.main import main; main()"
   ```

## Using the Application

When you start the application, you'll see a menu with the following options:

```
Todo List Application
=====================
1. View Task List
2. Add Task
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
Choose an option (1-7):
```

### Adding a Task
1. Select option 2 (Add Task)
2. Enter the task description when prompted
3. The task will be added to your list with status "Incomplete"

### Viewing Tasks
1. Select option 1 (View Task List)
2. All tasks will be displayed with their ID, description, and status

### Updating a Task
1. Select option 3 (Update Task)
2. Enter the ID of the task you want to update
3. Enter the new description for the task

### Deleting a Task
1. Select option 4 (Delete Task)
2. Enter the ID of the task you want to delete
3. Confirm the deletion if prompted

### Marking Tasks Complete/Incomplete
1. Select option 5 (Mark Task Complete) or 6 (Mark Task Incomplete)
2. Enter the ID of the task you want to update
3. The task status will be updated accordingly

## Error Handling

- If you enter an invalid task ID, the application will show an error message
- If you try to perform an operation on an empty list, the application will notify you
- If you enter an invalid menu option, the application will prompt you again

## Exiting the Application

Select option 7 (Exit) or use Ctrl+C to exit the application. Note that all tasks will be lost when the application exits since data is stored only in memory.