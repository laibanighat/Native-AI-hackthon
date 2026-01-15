"""
Task service for the Todo CLI application.

This module provides the business logic for task operations as specified in the
API contract.
"""

from typing import List
from ..models.task import Task, TaskList


class TaskService:
    """Provides business logic for task operations."""
    
    def __init__(self):
        """Initialize the TaskService with an empty TaskList."""
        self.task_list = TaskList()
    
    def create_task(self, title: str, description: str = "") -> int:
        """
        Create a new task.

        Args:
            title (str): The title of the task (required)
            description (str): The description of the task (optional)

        Returns:
            int: The unique ID of the created task

        Raises:
            ValueError: If title is empty
        """
        return self.task_list.add_task(title, description)
    
    def get_task(self, task_id: int) -> Task:
        """
        Get a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task: The requested Task object
            
        Raises:
            KeyError: If task_id does not exist
        """
        return self.task_list.get_task(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            List[Task]: List of all Task objects in the system
        """
        return self.task_list.get_all_tasks()
    
    def update_task(self, task_id: int, title: str, description: str) -> bool:
        """
        Update a task.
        
        Args:
            task_id (int): The ID of the task to update
            title (str): The new title for the task
            description (str): The new description for the task
            
        Returns:
            bool: True if update successful, False otherwise
        """
        return self.task_list.update_task(task_id, title, description)
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if deletion successful, False otherwise
        """
        return self.task_list.delete_task(task_id)
    
    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The ID of the task to mark complete
            
        Returns:
            bool: True if update successful, False otherwise
        """
        if task_id not in self.task_list.tasks:
            return False
        
        task = self.task_list.get_task(task_id)
        task.mark_complete()
        return True
    
    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id (int): The ID of the task to mark incomplete
            
        Returns:
            bool: True if update successful, False otherwise
        """
        if task_id not in self.task_list.tasks:
            return False
        
        task = self.task_list.get_task(task_id)
        task.mark_incomplete()
        return True