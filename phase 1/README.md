# Todo CLI Application

A command-line todo application built with Python that stores tasks in memory.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with their unique IDs and completion status
- Mark tasks as complete or incomplete
- Update task details
- Delete tasks
- Cross-platform compatibility

## Prerequisites

- Python 3.13 or higher

## Setup

No installation required! The application runs directly from Python source code.

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed

## Running the Application

Execute the main application file directly:

```bash
python src/todo_app.py
```

## Usage

Once the application is running, you can use the following commands:

### Add a Task
```bash
add "Task title" "Optional description"
```

### List All Tasks
```bash
list
```

### Update a Task
```bash
update <task_id> "New title" "Optional new description"
```

### Delete a Task
```bash
delete <task_id>
```

### Mark Task as Complete/Incomplete
```bash
complete <task_id>    # Mark as complete
incomplete <task_id>  # Mark as incomplete
```

### Get Help
```bash
help
```

### Exit the Application
```bash
exit
# or
quit
```

## Example Workflow
```bash
# Add a few tasks
add "Buy groceries" "Milk, bread, eggs"
add "Walk the dog"
add "Write report" "Finish the quarterly report"

# View all tasks
list

# Mark a task as complete
complete 2

# Update a task
update 1 "Buy weekly groceries" "Milk, bread, eggs, fruits, vegetables"

# Delete a task
delete 3

# View updated list
list
```

## Architecture

The application follows a clean architecture with:
- **CLI Layer**: Command parsing and user interaction (`src/cli/cli_interface.py`)
- **Service Layer**: Business logic for task operations (`src/services/task_service.py`)
- **Model Layer**: Data representation and in-memory storage (`src/models/task.py`)

## Testing

To run the tests:

```bash
# Install pytest if not already installed
pip install pytest

# Run all tests
pytest
```

The application includes:
- Unit tests for data models
- Integration tests for business logic
- Contract tests for CLI commands