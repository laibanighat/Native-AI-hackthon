"""
Main entry point for the Todo CLI application.

This module contains all the functionality for the Todo CLI application.
"""

import cmd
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


class TodoCLI(cmd.Cmd):
    """Command-line interface for the Todo application."""

    intro = "Welcome to the Todo CLI application. Type 'help' for available commands."
    prompt = "> "

    def __init__(self):
        """Initialize the CLI with a TaskService instance."""
        super().__init__()
        self.task_service = TaskService()

    def do_add(self, arg: str) -> bool:
        """
        Add a new task: add "title" "description"
        Description is optional.
        """
        args = self._parse_args(arg)
        if len(args) < 1:
            print("Error: Please provide at least a title. Usage: add \"title\" [\"description\"]")
            return False

        title = args[0]
        description = args[1] if len(args) > 1 else ""

        try:
            task_id = self.task_service.create_task(title, description)
            print(f"Task added with ID: {task_id}")
        except ValueError as e:
            print(f"Error: {e}")

        return False

    def do_list(self, arg: str) -> bool:
        """
        List all tasks: list
        Shows all tasks with their IDs and completion status.
        """
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks in the list.")
        else:
            for task in tasks:
                print(task)

        return False

    def do_complete(self, arg: str) -> bool:
        """
        Mark a task as complete: complete id
        """
        args = self._parse_args(arg)
        if len(args) != 1:
            print("Error: Please provide a task ID. Usage: complete id")
            return False

        try:
            task_id = int(args[0])
            result = self.task_service.mark_task_complete(task_id)
            if result:
                print(f"Task {task_id} marked as complete")
            else:
                print(f"Error: Task with ID {task_id} does not exist")
        except ValueError:
            print("Error: Task ID must be a number")

        return False

    def do_incomplete(self, arg: str) -> bool:
        """
        Mark a task as incomplete: incomplete id
        """
        args = self._parse_args(arg)
        if len(args) != 1:
            print("Error: Please provide a task ID. Usage: incomplete id")
            return False

        try:
            task_id = int(args[0])
            result = self.task_service.mark_task_incomplete(task_id)
            if result:
                print(f"Task {task_id} marked as incomplete")
            else:
                print(f"Error: Task with ID {task_id} does not exist")
        except ValueError:
            print("Error: Task ID must be a number")

        return False

    def do_update(self, arg: str) -> bool:
        """
        Update a task: update id "new_title" "new_description"
        New description is optional.
        """
        args = self._parse_args(arg)
        if len(args) < 2:
            print("Error: Please provide task ID and new title. Usage: update id \"new_title\" [\"new_description\"]")
            return False

        try:
            task_id = int(args[0])
            new_title = args[1]
            new_description = args[2] if len(args) > 2 else ""

            result = self.task_service.update_task(task_id, new_title, new_description)
            if result:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Error: Task with ID {task_id} does not exist")
        except ValueError:
            print("Error: Task ID must be a number")

        return False

    def do_delete(self, arg: str) -> bool:
        """
        Delete a task: delete id
        """
        args = self._parse_args(arg)
        if len(args) != 1:
            print("Error: Please provide a task ID. Usage: delete id")
            return False

        try:
            task_id = int(args[0])
            result = self.task_service.delete_task(task_id)
            if result:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Error: Task with ID {task_id} does not exist")
        except ValueError:
            print("Error: Task ID must be a number")

        return False

    def do_help(self, arg: str) -> bool:
        """
        Show help information: help [command]
        Shows available commands or help for a specific command.
        """
        if arg:
            # Show help for specific command
            super().do_help(arg)
        else:
            # Show general help
            print("\nAvailable commands:")
            print("  add \"title\" [\"description\"] - Add a new task")
            print("  list - List all tasks")
            print("  complete id - Mark a task as complete")
            print("  incomplete id - Mark a task as incomplete")
            print("  update id \"new_title\" [\"new_description\"] - Update a task")
            print("  delete id - Delete a task")
            print("  help - Show this help message")
            print("  quit - Exit the application")
            print("  exit - Exit the application")
            print("\nExamples:")
            print("  add \"Buy groceries\" \"Milk, bread, eggs\"")
            print("  list")
            print("  complete 1")
            print("  update 1 \"Buy groceries and cook dinner\" \"Milk, bread, eggs, chicken\"")
            print("  delete 1")
        return False

    def do_quit(self, arg: str) -> bool:
        """
        Quit the application: quit
        """
        print("Goodbye!")
        return True

    def do_exit(self, arg: str) -> bool:
        """
        Exit the application: exit
        """
        print("Goodbye!")
        return True

    def do_EOF(self, arg: str) -> bool:
        """
        Handle EOF (Ctrl+D) to exit the application.
        """
        print("\nGoodbye!")
        return True

    def _parse_args(self, arg: str) -> List[str]:
        """
        Parse command arguments, handling quoted strings.

        Args:
            arg (str): The argument string to parse

        Returns:
            List[str]: List of parsed arguments
        """
        args = []
        current_arg = ""
        in_quotes = False
        i = 0

        while i < len(arg):
            char = arg[i]

            if char == '"':
                in_quotes = not in_quotes
            elif char == ' ' and not in_quotes:
                if current_arg:
                    args.append(current_arg)
                    current_arg = ""
            else:
                current_arg += char

            i += 1

        if current_arg:
            args.append(current_arg)

        return args


def main():
    """Main function to start the Todo CLI application."""
    cli = TodoCLI()
    cli.cmdloop()


if __name__ == "__main__":
    main()