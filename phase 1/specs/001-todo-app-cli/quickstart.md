# Quickstart Guide: Todo In-Memory Python CLI Application

## Overview
This guide provides quick instructions to get started with the Todo CLI application.

## Prerequisites
- Python 3.13 or higher
- Command-line interface (Terminal, Command Prompt, PowerShell, etc.)

## Installation
No installation required! The application runs directly from Python source code.

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed

## Running the Application
Execute the main application file directly:

```bash
python src/todo_app.py
```

Or run it with the todo command:
```bash
python -m src.todo_app
```

## Basic Usage
Once the application is running, you can use the following commands:

### Add a Task
```bash
todo add "Task title" "Optional description"
```

### List All Tasks
```bash
todo list
```

### Update a Task
```bash
todo update <task_id> "New title" "Optional new description"
```

### Delete a Task
```bash
todo delete <task_id>
```

### Mark Task as Complete/Incomplete
```bash
todo complete <task_id> true    # Mark as complete
todo complete <task_id> false   # Mark as incomplete
```

### Get Help
```bash
todo help
```

### Exit the Application
```bash
todo exit
```

## Example Workflow
```bash
# Add a few tasks
todo add "Buy groceries" "Milk, bread, eggs"
todo add "Walk the dog"
todo add "Write report" "Finish the quarterly report"

# View all tasks
todo list

# Mark a task as complete
todo complete 2 true

# Update a task
todo update 1 "Buy weekly groceries" "Milk, bread, eggs, fruits, vegetables"

# Delete a task
todo delete 3

# View updated list
todo list
```

## Error Handling
The application provides clear error messages for invalid operations:
- Unknown commands
- Invalid task IDs
- Missing required arguments
- Invalid status values

## Project Structure
```
src/
├── todo_app.py          # Main application entry point
├── models/              # Data models (Task, etc.)
├── services/            # Business logic
├── cli/                 # Command-line interface handlers
└── lib/                 # Utility functions

tests/
├── unit/                # Unit tests
├── integration/         # Integration tests
└── contract/            # Contract tests
```

## Next Steps
1. Review the data model in `specs/001-todo-app-cli/data-model.md`
2. Check the API contracts in `specs/001-todo-app-cli/contracts/`
3. Look at implementation tasks in `specs/001-todo-app-cli/tasks.md` (after running `/sp.tasks`)