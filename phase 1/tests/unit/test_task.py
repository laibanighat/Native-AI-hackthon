"""
Unit tests for Task model in the Todo CLI application.
"""
import unittest
from src.models.task import Task, TaskList


class TestTask(unittest.TestCase):
    """Unit tests for the Task model."""

    def test_task_creation_with_title_and_description(self):
        """Test creating a task with title and description."""
        task = Task(1, "Test title", "Test description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)

    def test_task_creation_with_title_only(self):
        """Test creating a task with only a title."""
        task = Task(1, "Test title")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_task_creation_fails_with_empty_title(self):
        """Test that creating a task with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(1, "")

    def test_task_mark_complete(self):
        """Test marking a task as complete."""
        task = Task(1, "Test title")
        self.assertFalse(task.completed)
        task.mark_complete()
        self.assertTrue(task.completed)

    def test_task_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task(1, "Test title")
        task.mark_complete()
        self.assertTrue(task.completed)
        task.mark_incomplete()
        self.assertFalse(task.completed)

    def test_task_update_details(self):
        """Test updating task details."""
        task = Task(1, "Old title", "Old description")
        task.update_details("New title", "New description")
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "New description")

    def test_task_update_details_fails_with_empty_title(self):
        """Test that updating a task with empty title raises ValueError."""
        task = Task(1, "Old title", "Old description")
        with self.assertRaises(ValueError):
            task.update_details("", "New description")

    def test_task_string_representation(self):
        """Test string representation of a task."""
        task = Task(1, "Test title", "Test description")
        expected = "ID: 1 | [ ] Test title - Test description"
        self.assertEqual(str(task), expected)

        # Test with completed task
        task.mark_complete()
        expected_completed = "ID: 1 | [x] Test title - Test description"
        self.assertEqual(str(task), expected_completed)


class TestTaskList(unittest.TestCase):
    """Unit tests for the TaskList model."""

    def test_add_task(self):
        """Test adding a task to the list."""
        task_list = TaskList()
        task_id = task_list.add_task("Test title", "Test description")
        self.assertEqual(task_id, 1)
        self.assertEqual(len(task_list.tasks), 1)
        self.assertIn(1, task_list.tasks)

        # Add another task
        task_id2 = task_list.add_task("Test title 2")
        self.assertEqual(task_id2, 2)
        self.assertEqual(len(task_list.tasks), 2)
        self.assertIn(2, task_list.tasks)

    def test_get_task(self):
        """Test retrieving a task by ID."""
        task_list = TaskList()
        task_id = task_list.add_task("Test title", "Test description")

        task = task_list.get_task(task_id)
        self.assertEqual(task.id, task_id)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")

    def test_get_task_raises_keyerror_for_invalid_id(self):
        """Test that retrieving a non-existent task raises KeyError."""
        task_list = TaskList()
        with self.assertRaises(KeyError):
            task_list.get_task(999)

    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        task_list = TaskList()
        task_list.add_task("Title 1", "Description 1")
        task_list.add_task("Title 2", "Description 2")

        all_tasks = task_list.get_all_tasks()
        self.assertEqual(len(all_tasks), 2)

    def test_update_task(self):
        """Test updating a task."""
        task_list = TaskList()
        task_id = task_list.add_task("Old title", "Old description")

        result = task_list.update_task(task_id, "New title", "New description")
        self.assertTrue(result)

        updated_task = task_list.get_task(task_id)
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "New description")

    def test_update_task_returns_false_for_invalid_id(self):
        """Test that updating a non-existent task returns False."""
        task_list = TaskList()
        result = task_list.update_task(999, "New title", "New description")
        self.assertFalse(result)

    def test_delete_task(self):
        """Test deleting a task."""
        task_list = TaskList()
        task_id = task_list.add_task("Test title", "Test description")

        result = task_list.delete_task(task_id)
        self.assertTrue(result)
        self.assertEqual(len(task_list.tasks), 0)
        self.assertNotIn(task_id, task_list.tasks)

    def test_delete_task_returns_false_for_invalid_id(self):
        """Test that deleting a non-existent task returns False."""
        task_list = TaskList()
        result = task_list.delete_task(999)
        self.assertFalse(result)

    def test_find_task(self):
        """Test finding a task by ID."""
        task_list = TaskList()
        task_id = task_list.add_task("Test title", "Test description")

        self.assertTrue(task_list.find_task(task_id))
        self.assertFalse(task_list.find_task(999))