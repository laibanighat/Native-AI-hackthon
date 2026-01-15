# Data Model: Todo In-Memory Python CLI Application

## Overview
This document defines the data model for the Todo CLI application, including entity definitions, relationships, validation rules, and state transitions.

## Core Entities

### Task Entity
The Task entity represents a single todo item in the application.

**Fields**:
- `id` (Integer, Required, Unique)
  - Auto-generated unique identifier
  - Primary key for the task
  - Generated sequentially (1, 2, 3, ...)
  
- `title` (String, Required)
  - The main title/description of the task
  - Minimum length: 1 character
  - Maximum length: 255 characters
  
- `description` (String, Optional)
  - Additional details about the task
  - Can be empty string if not provided
  - Maximum length: 1000 characters
  
- `completed` (Boolean, Required)
  - Status of the task completion
  - Default value: `False`
  - `True` = completed, `False` = pending

**Sample Representation**:
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs, fruits",
    "completed": False
}
```

## Data Storage Model

### Task Storage Structure
Tasks are stored in-memory using a dictionary structure:

```python
tasks = {
    1: {"id": 1, "title": "Buy groceries", "description": "Milk, bread, eggs", "completed": False},
    2: {"id": 2, "title": "Walk the dog", "description": "", "completed": True},
    3: {"id": 3, "title": "Write report", "description": "Finish quarterly report", "completed": False}
}
```

### ID Generation Strategy
- New task IDs are generated using the formula: `max(tasks.keys()) + 1` if tasks exist, otherwise 1
- This ensures unique, sequential IDs even after task deletion
- IDs are never reused after deletion

## Validation Rules

### Task Creation Validation
1. **Title Required**: Task must have a title with at least 1 non-whitespace character
2. **Title Length**: Title must not exceed 255 characters
3. **Description Length**: Description must not exceed 1000 characters
4. **ID Uniqueness**: Each task must have a unique ID

### Task Update Validation
1. **Task Existence**: Task with given ID must exist before updating
2. **Title Validation**: Updated title must meet creation requirements
3. **Description Validation**: Updated description must meet creation requirements

### Task Status Update Validation
1. **Task Existence**: Task with given ID must exist before updating status
2. **Status Validity**: Status must be either `True` (completed) or `False` (incomplete)

## State Transitions

### Task Status Transitions
Tasks can transition between two states:
- `Incomplete` (completed: False) → `Complete` (completed: True)
- `Complete` (completed: True) → `Incomplete` (completed: False)

### Transition Rules
1. Any task can change from incomplete to complete
2. Any task can change from complete to incomplete
3. Task status changes do not affect other fields
4. Task status changes require a valid task ID

## Relationships

### Task Independence
- Tasks are independent of each other
- No parent-child relationships
- No dependency tracking between tasks
- No grouping or categorization of tasks

## Data Operations

### Create Operation
- Generate new unique ID
- Validate title and description
- Set initial completion status to `False`
- Add task to storage dictionary

### Read Operation
- Retrieve task by ID
- Return complete task information
- Handle case where task ID doesn't exist

### Update Operation
- Validate task ID exists
- Update title and/or description
- Preserve task ID and completion status
- Validate updated fields

### Delete Operation
- Remove task from storage by ID
- Handle case where task ID doesn't exist
- ID is not reused after deletion

### List Operation
- Return all tasks in storage
- Include all task fields in response
- Sort tasks by ID in ascending order

## Constraints

### Storage Constraints
1. **In-Memory Only**: All data stored in memory, no persistence
2. **No Size Limit**: No explicit limit on number of tasks (limited by system memory)
3. **Session Bound**: Data lost when application terminates

### Field Constraints
1. **ID Sequential**: IDs generated sequentially but may have gaps after deletions
2. **Title Required**: Title field cannot be empty or None
3. **Boolean Status**: Completed field must be a boolean value
4. **Immutable ID**: Task ID cannot be changed after creation

## Error Conditions

### Validation Errors
- Attempting to create task with empty title
- Attempting to update non-existent task
- Providing invalid task ID for operations
- Exceeding character limits for title or description

### Recovery Approach
- Return clear error messages to user
- Do not modify data on validation failure
- Maintain data integrity during all operations