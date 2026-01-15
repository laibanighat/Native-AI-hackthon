"""
Main entry point for the Todo CLI application.

This module initializes and runs the Todo CLI application.
"""

from cli.cli_interface import TodoCLI


def main():
    """Main function to start the Todo CLI application."""
    cli = TodoCLI()
    cli.cmdloop()


if __name__ == "__main__":
    main()