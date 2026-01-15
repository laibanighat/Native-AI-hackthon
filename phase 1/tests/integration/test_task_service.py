"""
Integration tests for the TaskService in the Todo CLI application.
"""
import pytest
from src.services.task_service import TaskService


class TestTaskService:
    """Integration tests for the TaskService."""
    
    def setup_method(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()

    def test_add_task_creates_task_with_unique_id_and_incomplete_status(self):
        """Test that adding a task creates it with unique ID and incomplete status."""
        task_id = self.service.create_task("Test title", "Test description")
        
        task = self.service.get_task(task_id)
        assert task.id == task_id
        assert task.title == "Test title"
        assert task.description == "Test description"
        assert task.completed is False

    def test_add_task_creates_task_with_empty_description_if_not_provided(self):
        """Test that adding a task without description creates it with empty description."""
        task_id = self.service.create_task("Test title")
        
        task = self.service.get_task(task_id)
        assert task.title == "Test title"
        assert task.description == ""

    def test_get_all_tasks_returns_empty_list_when_no_tasks(self):
        """Test that getting all tasks returns an empty list when no tasks exist."""
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 0

    def test_get_all_tasks_returns_all_tasks(self):
        """Test that getting all tasks returns all created tasks."""
        task_id1 = self.service.create_task("Title 1", "Description 1")
        task_id2 = self.service.create_task("Title 2", "Description 2")
        
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 2
        
        # Verify both tasks are present
        task_ids = [task.id for task in tasks]
        assert task_id1 in task_ids
        assert task_id2 in task_ids

    def test_update_task_updates_details_correctly(self):
        """Test that updating a task updates its details correctly."""
        task_id = self.service.create_task("Old title", "Old description")
        
        result = self.service.update_task(task_id, "New title", "New description")
        assert result is True
        
        updated_task = self.service.get_task(task_id)
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"

    def test_update_task_returns_false_for_invalid_id(self):
        """Test that updating a non-existent task returns False."""
        result = self.service.update_task(999, "New title", "New description")
        assert result is False

    def test_delete_task_removes_task_correctly(self):
        """Test that deleting a task removes it correctly."""
        task_id = self.service.create_task("Test title", "Test description")
        
        result = self.service.delete_task(task_id)
        assert result is True
        
        # Verify task no longer exists
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 0

    def test_delete_task_returns_false_for_invalid_id(self):
        """Test that deleting a non-existent task returns False."""
        result = self.service.delete_task(999)
        assert result is False

    def test_mark_task_complete_updates_status(self):
        """Test that marking a task complete updates its status."""
        task_id = self.service.create_task("Test title")
        
        result = self.service.mark_task_complete(task_id)
        assert result is True
        
        task = self.service.get_task(task_id)
        assert task.completed is True

    def test_mark_task_incomplete_updates_status(self):
        """Test that marking a task incomplete updates its status."""
        task_id = self.service.create_task("Test title")
        
        # First mark complete
        self.service.mark_task_complete(task_id)
        task = self.service.get_task(task_id)
        assert task.completed is True
        
        # Then mark incomplete
        result = self.service.mark_task_incomplete(task_id)
        assert result is True
        
        task = self.service.get_task(task_id)
        assert task.completed is False

    def test_mark_task_complete_returns_false_for_invalid_id(self):
        """Test that marking a non-existent task complete returns False."""
        result = self.service.mark_task_complete(999)
        assert result is False

    def test_mark_task_incomplete_returns_false_for_invalid_id(self):
        """Test that marking a non-existent task incomplete returns False."""
        result = self.service.mark_task_incomplete(999)
        assert result is False