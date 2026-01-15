"""
Unit tests for the TaskService.
"""

import unittest
from src.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    """Test cases for the TaskService."""
    
    def setUp(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()
    
    def test_create_task(self):
        """Test creating a task."""
        task_id = self.service.create_task("Test Title", "Test Description")
        
        self.assertEqual(task_id, 1)
        self.assertEqual(len(self.service.task_list.tasks), 1)
        
        task = self.service.get_task(task_id)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)
    
    def test_create_task_without_description(self):
        """Test creating a task with only a title."""
        task_id = self.service.create_task("Test Title")
        
        self.assertEqual(task_id, 1)
        task = self.service.get_task(task_id)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")
    
    def test_create_task_empty_title(self):
        """Test creating a task with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.create_task("", "Test Description")
    
    def test_get_task(self):
        """Test retrieving a task by ID."""
        created_id = self.service.create_task("Test Title", "Test Description")
        
        retrieved_task = self.service.get_task(created_id)
        self.assertEqual(retrieved_task.id, created_id)
        self.assertEqual(retrieved_task.title, "Test Title")
        self.assertEqual(retrieved_task.description, "Test Description")
    
    def test_get_task_nonexistent(self):
        """Test retrieving a non-existent task raises KeyError."""
        with self.assertRaises(KeyError):
            self.service.get_task(999)
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        self.service.create_task("Title 1", "Description 1")
        self.service.create_task("Title 2", "Description 2")
        
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        
        titles = [task.title for task in tasks]
        self.assertIn("Title 1", titles)
        self.assertIn("Title 2", titles)
    
    def test_get_all_tasks_empty(self):
        """Test retrieving all tasks when none exist."""
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)
        self.assertEqual(tasks, [])
    
    def test_update_task(self):
        """Test updating a task."""
        task_id = self.service.create_task("Old Title", "Old Description")
        
        result = self.service.update_task(task_id, "New Title", "New Description")
        self.assertTrue(result)
        
        updated_task = self.service.get_task(task_id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
    
    def test_update_task_nonexistent(self):
        """Test updating a non-existent task."""
        result = self.service.update_task(999, "New Title", "New Description")
        self.assertFalse(result)
    
    def test_delete_task(self):
        """Test deleting a task."""
        task_id = self.service.create_task("Test Title", "Test Description")
        
        self.assertEqual(len(self.service.task_list.tasks), 1)
        result = self.service.delete_task(task_id)
        self.assertTrue(result)
        self.assertEqual(len(self.service.task_list.tasks), 0)
    
    def test_delete_task_nonexistent(self):
        """Test deleting a non-existent task."""
        result = self.service.delete_task(999)
        self.assertFalse(result)
    
    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task_id = self.service.create_task("Test Title", "Test Description")
        task = self.service.get_task(task_id)
        self.assertFalse(task.completed)
        
        result = self.service.mark_task_complete(task_id)
        self.assertTrue(result)
        
        updated_task = self.service.get_task(task_id)
        self.assertTrue(updated_task.completed)
    
    def test_mark_task_complete_nonexistent(self):
        """Test marking a non-existent task as complete."""
        result = self.service.mark_task_complete(999)
        self.assertFalse(result)
    
    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task_id = self.service.create_task("Test Title", "Test Description")
        self.service.mark_task_complete(task_id)
        
        task = self.service.get_task(task_id)
        self.assertTrue(task.completed)
        
        result = self.service.mark_task_incomplete(task_id)
        self.assertTrue(result)
        
        updated_task = self.service.get_task(task_id)
        self.assertFalse(updated_task.completed)
    
    def test_mark_task_incomplete_nonexistent(self):
        """Test marking a non-existent task as incomplete."""
        result = self.service.mark_task_incomplete(999)
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()