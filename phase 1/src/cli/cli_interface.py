"""
CLI interface for the Todo CLI application.

This module provides the command-line interface using Python's cmd module.
"""

import cmd
from typing import List
import sys
import os
# Add the src directory to the path so we can import from services
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from src.services.task_service import TaskService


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