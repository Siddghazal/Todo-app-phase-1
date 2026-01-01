# CLI Contracts: Console Todo Application

## Overview
This document defines the CLI interface contracts for the Console Todo Application. Since this is a console application without a traditional API, these contracts define the expected user interactions and system responses.

## Command Structure
The application uses a menu-driven interface where users select options by number.

## Operations

### 1. View Task List
- **User Action**: Select option 1 from the main menu
- **System Response**: Display all tasks with their ID, description, and status
- **Format**: 
  ```
  ID  Description              Status
  --  -----------              ------
  1   Buy groceries            Incomplete
  2   Walk the dog             Complete
  ```
- **Error Cases**: 
  - If no tasks exist: Display "No tasks in the list"

### 2. Add Task
- **User Action**: Select option 2 from the main menu
- **System Response**: Prompt for task description
- **Input Format**: Free text up to 500 characters
- **Success Response**: Confirm task added with its ID
- **Error Cases**: 
  - If description is empty: Display error and prompt again

### 3. Update Task
- **User Action**: Select option 3 from the main menu
- **System Response**: Prompt for task ID and new description
- **Input Format**: Integer ID and free text description
- **Success Response**: Confirm task updated
- **Error Cases**: 
  - If ID doesn't exist: Display error and return to menu
  - If description is empty: Display error and prompt again

### 4. Delete Task
- **User Action**: Select option 4 from the main menu
- **System Response**: Prompt for task ID
- **Input Format**: Integer ID
- **Success Response**: Confirm task deleted
- **Error Cases**: 
  - If ID doesn't exist: Display error and return to menu

### 5. Mark Task Complete
- **User Action**: Select option 5 from the main menu
- **System Response**: Prompt for task ID
- **Input Format**: Integer ID
- **Success Response**: Confirm task marked as complete
- **Error Cases**: 
  - If ID doesn't exist: Display error and return to menu

### 6. Mark Task Incomplete
- **User Action**: Select option 6 from the main menu
- **System Response**: Prompt for task ID
- **Input Format**: Integer ID
- **Success Response**: Confirm task marked as incomplete
- **Error Cases**: 
  - If ID doesn't exist: Display error and return to menu

### 7. Exit
- **User Action**: Select option 7 from the main menu
- **System Response**: Exit the application
- **Data Loss Notice**: All in-memory data will be lost