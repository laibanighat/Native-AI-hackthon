"""
Task model for the Todo CLI application.

This module defines the Task entity and TaskList collection as specified in the
data model.
"""

from typing import List, Dict, Optional


class Task:
    """Represents a single todo item with a unique ID, title, description, and completion status."""
    
    def __init__(self, task_id: int, title: str, description: str = ""):
        """
        Initialize a Task object.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Description of the task (optional)
        """
        if not title:
            raise ValueError("Title cannot be empty")
        
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = False
    
    def mark_complete(self) -> None:
        """Mark the task as complete."""
        self.completed = True
    
    def mark_incomplete(self) -> None:
        """Mark the task as incomplete."""
        self.completed = False
    
    def update_details(self, title: str, description: str) -> None:
        """
        Update the task details.
        
        Args:
            title (str): New title for the task
            description (str): New description for the task
        """
        if not title:
            raise ValueError("Title cannot be empty")
        
        self.title = title
        self.description = description
    
    def __str__(self) -> str:
        """Return a string representation of the task for display."""
        status = "x" if self.completed else " "
        return f"ID: {self.id} | [{status}] {self.title} - {self.description}"
    
    def __repr__(self) -> str:
        """Return a detailed string representation of the task."""
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"


class TaskList:
    """Collection of Task entities managed in memory."""
    
    def __init__(self):
        """Initialize an empty TaskList with next_id starting at 1."""
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1
    
    def add_task(self, title: str, description: str = "") -> int:
        """
        Insert a new Task object into the collection.
        
        Args:
            title (str): Title of the new task
            description (str): Description of the new task (optional)
            
        Returns:
            int: The ID of the newly created task
        """
        task_id = self.next_id
        task = Task(task_id, title, description)
        self.tasks[task_id] = task
        self.next_id += 1
        return task_id
    
    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a Task object by its ID.
        
        Args:
            task_id (int): ID of the task to retrieve
            
        Returns:
            Task: The requested Task object
            
        Raises:
            KeyError: If task_id does not exist
        """
        if task_id not in self.tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        return self.tasks[task_id]
    
    def get_all_tasks(self) -> List[Task]:
        """
        Return all Task objects in the collection.
        
        Returns:
            List[Task]: List of all Task objects
        """
        return list(self.tasks.values())
    
    def update_task(self, task_id: int, title: str, description: str) -> bool:
        """
        Modify an existing Task object.
        
        Args:
            task_id (int): ID of the task to update
            title (str): New title for the task
            description (str): New description for the task
            
        Returns:
            bool: True if update successful, False otherwise
        """
        if task_id not in self.tasks:
            return False
        
        try:
            self.tasks[task_id].update_details(title, description)
            return True
        except ValueError:
            return False
    
    def delete_task(self, task_id: int) -> bool:
        """
        Remove a Task object from the collection.
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if deletion successful, False otherwise
        """
        if task_id not in self.tasks:
            return False
        
        del self.tasks[task_id]
        return True
    
    def find_task(self, task_id: int) -> bool:
        """
        Check if a task with a given ID exists.
        
        Args:
            task_id (int): ID of the task to find
            
        Returns:
            bool: True if task exists, False otherwise
        """
        return task_id in self.tasks