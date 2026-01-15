# API Contract: Todo In-Memory Python Console Application

## Overview
This document describes the internal API contracts for the Todo CLI application. Since this is a command-line application with in-memory storage, the "API" refers to the internal interfaces between components.

## Task Service Contract

### Task Creation
- Method: `create_task(title: str, description: str) -> int`
- Parameters:
  - title (str): The title of the task (required)
  - description (str): The description of the task (optional)
- Returns: int (the unique ID of the created task)
- Errors: ValueError if title is empty

### Task Retrieval
- Method: `get_task(task_id: int) -> Task`
- Parameters:
  - task_id (int): The ID of the task to retrieve
- Returns: Task object
- Errors: KeyError if task_id does not exist

### Task Listing
- Method: `get_all_tasks() -> List[Task]`
- Parameters: None
- Returns: List of all Task objects in the system

### Task Update
- Method: `update_task(task_id: int, title: str, description: str) -> bool`
- Parameters:
  - task_id (int): The ID of the task to update
  - title (str): The new title for the task
  - description (str): The new description for the task
- Returns: bool (True if update successful, False otherwise)
- Errors: KeyError if task_id does not exist

### Task Deletion
- Method: `delete_task(task_id: int) -> bool`
- Parameters:
  - task_id (int): The ID of the task to delete
- Returns: bool (True if deletion successful, False otherwise)
- Errors: KeyError if task_id does not exist

### Task Status Update
- Method: `mark_task_complete(task_id: int) -> bool`
- Parameters:
  - task_id (int): The ID of the task to mark complete
- Returns: bool (True if update successful, False otherwise)
- Errors: KeyError if task_id does not exist

- Method: `mark_task_incomplete(task_id: int) -> bool`
- Parameters:
  - task_id (int): The ID of the task to mark incomplete
- Returns: bool (True if update successful, False otherwise)
- Errors: KeyError if task_id does not exist

## Task Model Contract

### Attributes
- id (int): Unique identifier for the task
- title (str): Title of the task
- description (str): Description of the task
- completed (bool): Completion status of the task

### Methods
- `__init__(self, task_id: int, title: str, description: str = "")`
- `mark_complete(self) -> None`
- `mark_incomplete(self) -> None`
- `update_details(self, title: str, description: str) -> None`
- `__str__(self) -> str`
- `__repr__(self) -> str`