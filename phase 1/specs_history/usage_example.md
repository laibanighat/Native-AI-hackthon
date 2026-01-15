# Project Setup and Execution Example

## Initial Setup

```bash
# Create the required directory structure
mkdir -p src specs_history

# Add the core application
# (todo_app.py created)

# Add documentation
# (README.md and constitution.md created)
```

## Usage Example

```bash
# Run the application
python src/todo_app.py

# Sample session:
# > add "Buy groceries" "Milk, bread, eggs"
# Added task with ID: 1
# > add "Finish report" "Complete the quarterly report"
# Added task with ID: 2
# > view
# [O] ID: 1 | Title: Buy groceries | Description: Milk, bread, eggs
# [O] ID: 2 | Title: Finish report | Description: Complete the quarterly report
# > complete 1
# Marked task with ID 1 as complete.
# > view
# [X] ID: 1 | Title: Buy groceries | Description: Milk, bread, eggs
# [O] ID: 2 | Title: Finish report | Description: Complete the quarterly report
# > exit
# Goodbye!
```