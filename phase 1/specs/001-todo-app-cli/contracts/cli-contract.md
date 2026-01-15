# CLI Contract: Todo In-Memory Python CLI Application

## Overview
This document specifies the command-line interface contracts for the Todo application. It defines the commands, their arguments, options, and expected behavior.

## Command Structure
The application follows the pattern: `todo [command] [arguments]`

## Commands Specification

### 1. Add Command
**Command**: `add`
**Description**: Adds a new task to the todo list
**Usage**: `todo add <title> [description]`
**Arguments**:
- `title` (required): The title of the task (string, 1-255 characters)
- `description` (optional): Additional details about the task (string, 0-1000 characters)

**Success Response**:
- Task is added to the list
- Unique ID is assigned automatically
- Completion status is set to incomplete
- Confirmation message: "Task added successfully with ID: [ID]"

**Error Responses**:
- If title is missing: "Error: Title is required for adding a task"
- If title exceeds 255 characters: "Error: Title must not exceed 255 characters"
- If description exceeds 1000 characters: "Error: Description must not exceed 1000 characters"

**Examples**:
```
todo add "Buy groceries"
todo add "Write report" "Finish the quarterly report for review"
```

### 2. List Command
**Command**: `list`
**Description**: Displays all tasks with their IDs and completion status
**Usage**: `todo list`
**Arguments**: None

**Success Response**:
- Displays a formatted table of all tasks
- Columns: ID, Title, Description, Status
- Status shows as "Complete" or "Incomplete"
- If no tasks exist: "No tasks in the list"

**Error Responses**: None

**Examples**:
```
todo list
```

**Sample Output**:
```
ID    Title              Description                    Status
1     Buy groceries      Milk, bread, eggs              Incomplete
2     Walk the dog       Daily exercise                 Complete
3     Write report       Quarterly report               Incomplete
```

### 3. Update Command
**Command**: `update`
**Description**: Updates the title and/or description of an existing task
**Usage**: `todo update <id> [title] [description]`
**Arguments**:
- `id` (required): The ID of the task to update (integer)
- `title` (optional): New title for the task (string, 1-255 characters)
- `description` (optional): New description for the task (string, 0-1000 characters)

**Success Response**:
- Task details are updated
- Confirmation message: "Task [ID] updated successfully"

**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID [ID] does not exist"
- If title exceeds 255 characters: "Error: Title must not exceed 255 characters"
- If description exceeds 1000 characters: "Error: Description must not exceed 1000 characters"

**Examples**:
```
todo update 1 "Buy weekly groceries"
todo update 2 "Walk the dog" "Daily exercise and training"
```

### 4. Delete Command
**Command**: `delete`
**Description**: Removes a task from the todo list
**Usage**: `todo delete <id>`
**Arguments**:
- `id` (required): The ID of the task to delete (integer)

**Success Response**:
- Task is removed from the list
- Confirmation message: "Task [ID] deleted successfully"

**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID [ID] does not exist"

**Examples**:
```
todo delete 1
```

### 5. Complete Command
**Command**: `complete`
**Description**: Marks a task as complete or incomplete
**Usage**: `todo complete <id> <status>`
**Arguments**:
- `id` (required): The ID of the task to update (integer)
- `status` (required): The completion status (string: "true", "false", "complete", "incomplete")

**Success Response**:
- Task completion status is updated
- Confirmation message: "Task [ID] marked as [status]"

**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID [ID] does not exist"
- If status is invalid: "Error: Status must be one of: true, false, complete, incomplete"

**Examples**:
```
todo complete 1 true
todo complete 2 complete
todo complete 3 false
todo complete 4 incomplete
```

### 6. Help Command
**Command**: `help`
**Description**: Displays help information about available commands
**Usage**: `todo help [command]`
**Arguments**:
- `command` (optional): Specific command to get help for

**Success Response**:
- If no command specified: Shows general help with all commands
- If command specified: Shows detailed help for that command

**Error Responses**: None

**Examples**:
```
todo help
todo help add
```

### 7. Exit Command
**Command**: `exit`
**Description**: Exits the application
**Usage**: `todo exit`
**Arguments**: None

**Success Response**:
- Application terminates gracefully
- Confirmation message: "Exiting todo application. Goodbye!"

**Error Responses**: None

**Examples**:
```
todo exit
```

## Common Error Handling

### Invalid Command
**Condition**: User enters an unrecognized command
**Response**: "Error: Unknown command '[command]'. Use 'todo help' for available commands."

### Missing Arguments
**Condition**: Required arguments are not provided
**Response**: "Error: [Specific error message about missing arguments]"

### Invalid Arguments
**Condition**: Arguments don't match expected format or constraints
**Response**: "Error: [Specific error message about invalid arguments]"

## Input/Output Format

### Input
- Commands are entered as space-separated tokens
- Arguments containing spaces should be quoted
- Case-sensitive command names

### Output
- Success messages start with "Task [ID] [action] successfully"
- Error messages start with "Error: "
- List output is formatted in a table with headers
- All output uses standard output stream
- Error messages use standard error stream

## Validation Rules

1. Task IDs must be positive integers that exist in the current task list
2. Title must be 1-255 characters when provided
3. Description must be 0-1000 characters when provided
4. Status values for complete command must be one of: "true", "false", "complete", "incomplete"
5. Commands are case-sensitive