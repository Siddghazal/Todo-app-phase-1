"""
Main CLI interface for the Todo application.
"""
import sys
from typing import Optional
from src.todo_app.services.task_service import TaskService
from src.todo_app.validation import validate_task_description, validate_task_id


class TodoCLI:
    """
    Command-line interface for the Todo application.
    """
    
    def __init__(self):
        """Initialize the CLI with a task service."""
        self.service = TaskService()
    
    def display_menu(self):
        """Display the main menu."""
        print("\nTodo List Application")
        print("=====================")
        print("1. View Task List")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
    
    def get_user_choice(self) -> str:
        """Get and validate user menu choice."""
        while True:
            try:
                choice = input("\nChoose an option (1-7): ").strip()
                if choice in ["1", "2", "3", "4", "5", "6", "7"]:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 7.")
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                sys.exit(0)
    
    def handle_view_tasks(self):
        """Handle the view tasks option."""
        tasks = self.service.get_all_tasks()
        
        if not tasks:
            print("\nNo tasks in the list")
            return
        
        print("\nID  Description              Status")
        print("--  -----------              ------")
        for task in tasks:
            status = "✓" if task.status == "Complete" else "○"
            print(f"{task.id:<3} {task.description:<24} {status}")
    
    def handle_add_task(self):
        """Handle the add task option."""
        while True:
            description = input("\nEnter task description: ").strip()
            
            if validate_task_description(description):
                task = self.service.add_task(description)
                print(f"Task added successfully with ID {task.id}")
                break
            else:
                print("Invalid task description. Please enter a non-empty description with less than 500 characters.")
    
    def handle_update_task(self):
        """Handle the update task option."""
        if self.service.is_empty():
            print("\nNo tasks in the list")
            return
        
        while True:
            task_id_input = input("\nEnter task ID to update: ").strip()
            
            if not validate_task_id(task_id_input):
                print("Invalid task ID. Please enter a positive integer.")
                continue
            
            task_id = int(task_id_input)
            
            if not self.service.validate_task_id(task_id):
                print(f"Task with ID {task_id} does not exist.")
                continue
            
            break
        
        while True:
            new_description = input(f"Enter new description for task {task_id}: ").strip()
            
            if validate_task_description(new_description):
                try:
                    updated_task = self.service.update_task(task_id, new_description)
                    print(f"Task {updated_task.id} updated successfully")
                    break
                except Exception as e:
                    print(f"Error updating task: {e}")
                    break
            else:
                print("Invalid task description. Please enter a non-empty description with less than 500 characters.")
    
    def handle_delete_task(self):
        """Handle the delete task option."""
        if self.service.is_empty():
            print("\nNo tasks in the list")
            return
        
        while True:
            task_id_input = input("\nEnter task ID to delete: ").strip()
            
            if not validate_task_id(task_id_input):
                print("Invalid task ID. Please enter a positive integer.")
                continue
            
            task_id = int(task_id_input)
            
            if not self.service.validate_task_id(task_id):
                print(f"Task with ID {task_id} does not exist.")
                continue
            
            break
        
        try:
            result = self.service.delete_task(task_id)
            if result:
                print(f"Task {task_id} deleted successfully")
        except Exception as e:
            print(f"Error deleting task: {e}")
    
    def handle_mark_complete(self):
        """Handle the mark task complete option."""
        if self.service.is_empty():
            print("\nNo tasks in the list")
            return
        
        while True:
            task_id_input = input("\nEnter task ID to mark complete: ").strip()
            
            if not validate_task_id(task_id_input):
                print("Invalid task ID. Please enter a positive integer.")
                continue
            
            task_id = int(task_id_input)
            
            if not self.service.validate_task_id(task_id):
                print(f"Task with ID {task_id} does not exist.")
                continue
            
            break
        
        try:
            task = self.service.mark_task_complete(task_id)
            print(f"Task {task.id} marked as complete")
        except Exception as e:
            print(f"Error marking task complete: {e}")
    
    def handle_mark_incomplete(self):
        """Handle the mark task incomplete option."""
        if self.service.is_empty():
            print("\nNo tasks in the list")
            return
        
        while True:
            task_id_input = input("\nEnter task ID to mark incomplete: ").strip()
            
            if not validate_task_id(task_id_input):
                print("Invalid task ID. Please enter a positive integer.")
                continue
            
            task_id = int(task_id_input)
            
            if not self.service.validate_task_id(task_id):
                print(f"Task with ID {task_id} does not exist.")
                continue
            
            break
        
        try:
            task = self.service.mark_task_incomplete(task_id)
            print(f"Task {task.id} marked as incomplete")
        except Exception as e:
            print(f"Error marking task incomplete: {e}")
    
    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo List Application!")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == "1":
                self.handle_view_tasks()
            elif choice == "2":
                self.handle_add_task()
            elif choice == "3":
                self.handle_update_task()
            elif choice == "4":
                self.handle_delete_task()
            elif choice == "5":
                self.handle_mark_complete()
            elif choice == "6":
                self.handle_mark_incomplete()
            elif choice == "7":
                print("\nGoodbye!")
                sys.exit(0)


def main():
    """Main entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()