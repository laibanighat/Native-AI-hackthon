"""
Contract tests for the CLI commands in the Todo CLI application.
"""
import pytest
import sys
import io
from contextlib import redirect_stdout
from src.cli.cli_interface import TodoCLI
from src.services.task_service import TaskService


class TestAddCommand:
    """Contract tests for the add command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        # Create a CLI instance with a fresh service
        self.cli = TodoCLI()
        # Reset the task list to ensure clean state
        self.cli.task_service = TaskService()

    def test_add_command_creates_task_with_title_and_description(self):
        """Test that add command creates a task with title and description."""
        # Capture the output
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('add "Test title" "Test description"')
        
        output = f.getvalue().strip()
        # Should confirm task was added with an ID
        assert "Task added with ID:" in output
        
        # Verify the task was actually created
        tasks = self.cli.task_service.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        assert task.title == "Test title"
        assert task.description == "Test description"
        assert task.completed is False

    def test_add_command_creates_task_with_title_only(self):
        """Test that add command creates a task with only a title."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('add "Test title"')
        
        output = f.getvalue().strip()
        assert "Task added with ID:" in output
        
        tasks = self.cli.task_service.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        assert task.title == "Test title"
        assert task.description == ""

    def test_add_command_handles_empty_title_error(self):
        """Test that add command handles empty title with appropriate error."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('add ""')
        
        output = f.getvalue().strip()
        assert "Error:" in output

    def test_add_command_handles_missing_title_error(self):
        """Test that add command handles missing title with appropriate error."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('add')
        
        output = f.getvalue().strip()
        assert "Error:" in output


class TestListCommand:
    """Contract tests for the list command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        self.cli.task_service = TaskService()

    def test_list_command_shows_all_tasks(self):
        """Test that list command shows all tasks with IDs and status."""
        # Add some tasks first
        self.cli.task_service.create_task("Task 1", "Description 1")
        self.cli.task_service.create_task("Task 2", "Description 2")
        
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('list')
        
        output = f.getvalue().strip()
        assert "Task 1" in output
        assert "Task 2" in output
        assert "ID:" in output

    def test_list_command_shows_empty_message_when_no_tasks(self):
        """Test that list command shows appropriate message when no tasks exist."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('list')
        
        output = f.getvalue().strip()
        assert "No tasks in the list." in output


class TestCompleteCommand:
    """Contract tests for the complete command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        self.cli.task_service = TaskService()

    def test_complete_command_marks_task_as_complete(self):
        """Test that complete command marks a task as complete."""
        task_id = self.cli.task_service.create_task("Test task")
        
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd(f'complete {task_id}')
        
        output = f.getvalue().strip()
        assert f"Task {task_id} marked as complete" in output
        
        task = self.cli.task_service.get_task(task_id)
        assert task.completed is True

    def test_complete_command_handles_invalid_id(self):
        """Test that complete command handles invalid ID with appropriate error."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('complete 999')
        
        output = f.getvalue().strip()
        assert "Error: Task with ID 999 does not exist" in output


class TestIncompleteCommand:
    """Contract tests for the incomplete command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        self.cli.task_service = TaskService()

    def test_incomplete_command_marks_task_as_incomplete(self):
        """Test that incomplete command marks a task as incomplete."""
        task_id = self.cli.task_service.create_task("Test task")
        # First mark as complete
        self.cli.task_service.mark_task_complete(task_id)
        
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd(f'incomplete {task_id}')
        
        output = f.getvalue().strip()
        assert f"Task {task_id} marked as incomplete" in output
        
        task = self.cli.task_service.get_task(task_id)
        assert task.completed is False

    def test_incomplete_command_handles_invalid_id(self):
        """Test that incomplete command handles invalid ID with appropriate error."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('incomplete 999')
        
        output = f.getvalue().strip()
        assert "Error: Task with ID 999 does not exist" in output


class TestUpdateCommand:
    """Contract tests for the update command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        self.cli.task_service = TaskService()

    def test_update_command_updates_task_details(self):
        """Test that update command updates task details."""
        task_id = self.cli.task_service.create_task("Old title", "Old description")
        
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd(f'update {task_id} "New title" "New description"')
        
        output = f.getvalue().strip()
        assert f"Task {task_id} updated successfully" in output
        
        task = self.cli.task_service.get_task(task_id)
        assert task.title == "New title"
        assert task.description == "New description"

    def test_update_command_handles_invalid_id(self):
        """Test that update command handles invalid ID with appropriate error."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('update 999 "New title" "New description"')
        
        output = f.getvalue().strip()
        assert "Error: Task with ID 999 does not exist" in output


class TestDeleteCommand:
    """Contract tests for the delete command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        self.cli.task_service = TaskService()

    def test_delete_command_removes_task(self):
        """Test that delete command removes a task."""
        task_id = self.cli.task_service.create_task("Test task")
        
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd(f'delete {task_id}')
        
        output = f.getvalue().strip()
        assert f"Task {task_id} deleted successfully" in output
        
        # Verify task no longer exists
        tasks = self.cli.task_service.get_all_tasks()
        assert len(tasks) == 0

    def test_delete_command_handles_invalid_id(self):
        """Test that delete command handles invalid ID with appropriate error."""
        f = io.StringIO()
        with redirect_stdout(f):
            self.cli.onecmd('delete 999')
        
        output = f.getvalue().strip()
        assert "Error: Task with ID 999 does not exist" in output