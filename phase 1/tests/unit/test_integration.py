"""
Integration tests for all user stories in the Todo CLI application.
"""

import unittest
import sys
import os
# Add the src directory to the path so we can import from services
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from src.services.task_service import TaskService


class TestUserStoryIntegration(unittest.TestCase):
    """Integration tests for all user stories."""
    
    def setUp(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()
    
    def test_user_story_1_add_new_tasks(self):
        """Test User Story 1: Add New Tasks (Priority: P1)."""
        # Test adding task with both title and description
        task_id = self.service.create_task("Buy groceries", "Milk, bread, eggs")
        self.assertEqual(task_id, 1)
        
        task = self.service.get_task(task_id)
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "Milk, bread, eggs")
        self.assertFalse(task.completed)
        
        # Test adding task with only title
        task_id2 = self.service.create_task("Finish report")
        self.assertEqual(task_id2, 2)
        
        task2 = self.service.get_task(task_id2)
        self.assertEqual(task2.title, "Finish report")
        self.assertEqual(task2.description, "")
        self.assertFalse(task2.completed)
        
        # Test that error is raised when title is empty
        with self.assertRaises(ValueError):
            self.service.create_task("")
    
    def test_user_story_2_view_task_list(self):
        """Test User Story 2: View Task List (Priority: P1)."""
        # Add some tasks
        self.service.create_task("Task 1", "Description 1")
        self.service.create_task("Task 2", "Description 2")
        
        # Get all tasks
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        
        titles = [task.title for task in tasks]
        self.assertIn("Task 1", titles)
        self.assertIn("Task 2", titles)
        
        # Test viewing task list when no tasks exist
        empty_service = TaskService()
        empty_tasks = empty_service.get_all_tasks()
        self.assertEqual(len(empty_tasks), 0)
    
    def test_user_story_3_mark_tasks_complete_incomplete(self):
        """Test User Story 3: Mark Tasks Complete/Incomplete (Priority: P2)."""
        # Add a task
        task_id = self.service.create_task("Test task", "Test description")
        task = self.service.get_task(task_id)
        self.assertFalse(task.completed)
        
        # Mark as complete
        result = self.service.mark_task_complete(task_id)
        self.assertTrue(result)
        
        task = self.service.get_task(task_id)
        self.assertTrue(task.completed)
        
        # Mark as incomplete
        result = self.service.mark_task_incomplete(task_id)
        self.assertTrue(result)
        
        task = self.service.get_task(task_id)
        self.assertFalse(task.completed)
        
        # Test error handling when marking non-existent task
        result = self.service.mark_task_complete(999)
        self.assertFalse(result)
        
        result = self.service.mark_task_incomplete(999)
        self.assertFalse(result)
    
    def test_user_story_4_update_task_details(self):
        """Test User Story 4: Update Task Details (Priority: P2)."""
        # Add a task
        task_id = self.service.create_task("Old title", "Old description")
        task = self.service.get_task(task_id)
        self.assertEqual(task.title, "Old title")
        self.assertEqual(task.description, "Old description")
        
        # Update both title and description
        result = self.service.update_task(task_id, "New title", "New description")
        self.assertTrue(result)
        
        task = self.service.get_task(task_id)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "New description")
        
        # Test error handling when updating non-existent task
        result = self.service.update_task(999, "New title", "New description")
        self.assertFalse(result)
    
    def test_user_story_5_delete_tasks(self):
        """Test User Story 5: Delete Tasks (Priority: P3)."""
        # Add some tasks
        task_id1 = self.service.create_task("Task 1", "Description 1")
        task_id2 = self.service.create_task("Task 2", "Description 2")
        
        # Verify both tasks exist
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        
        # Delete one task
        result = self.service.delete_task(task_id1)
        self.assertTrue(result)
        
        # Verify only one task remains
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        
        # Verify the remaining task is still there
        remaining_task = self.service.get_task(task_id2)
        self.assertEqual(remaining_task.title, "Task 2")
        
        # Verify the deleted task no longer exists
        with self.assertRaises(KeyError):
            self.service.get_task(task_id1)
        
        # Test error handling when deleting non-existent task
        result = self.service.delete_task(999)
        self.assertFalse(result)
    
    def test_complete_user_flow(self):
        """Test a complete user flow combining all user stories."""
        # Add tasks
        task_id1 = self.service.create_task("Buy groceries", "Milk, bread, eggs")
        task_id2 = self.service.create_task("Finish report", "Complete quarterly report")
        
        # Verify tasks were added
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        
        # Update a task
        result = self.service.update_task(task_id1, "Buy groceries", "Milk, bread, eggs, cheese")
        self.assertTrue(result)
        
        # Mark a task as complete
        result = self.service.mark_task_complete(task_id1)
        self.assertTrue(result)
        
        # Verify the task is marked complete
        task = self.service.get_task(task_id1)
        self.assertTrue(task.completed)
        self.assertEqual(task.description, "Milk, bread, eggs, cheese")
        
        # Delete a task
        result = self.service.delete_task(task_id2)
        self.assertTrue(result)
        
        # Verify only one task remains
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        
        # Verify the remaining task is the one we didn't delete
        remaining_task = self.service.get_task(task_id1)
        self.assertEqual(remaining_task.title, "Buy groceries")


if __name__ == "__main__":
    unittest.main()