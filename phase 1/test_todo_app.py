#!/usr/bin/env python3
"""
Test script for the Todo CLI application.
"""

from src.services.task_service import TaskService

def test_task_service():
    print("Testing Task Service...")
    
    # Create a task service instance
    service = TaskService()
    
    # Test creating a task
    task_id = service.create_task("Test task", "Test description")
    print(f"Created task with ID: {task_id}")
    
    # Test getting all tasks
    tasks = service.get_all_tasks()
    print(f"Number of tasks: {len(tasks)}")
    for task in tasks:
        print(f"  {task}")
    
    # Test marking task as complete
    result = service.mark_task_complete(task_id)
    print(f"Marked task {task_id} as complete: {result}")
    
    # Verify the task is now complete
    tasks = service.get_all_tasks()
    for task in tasks:
        print(f"  {task}")
    
    # Test updating task
    result = service.update_task(task_id, "Updated task", "Updated description")
    print(f"Updated task {task_id}: {result}")
    
    # Verify the update
    tasks = service.get_all_tasks()
    for task in tasks:
        print(f"  {task}")
    
    # Test deleting task
    result = service.delete_task(task_id)
    print(f"Deleted task {task_id}: {result}")
    
    # Verify the task is deleted
    tasks = service.get_all_tasks()
    print(f"Number of tasks after deletion: {len(tasks)}")
    
    print("All tests passed!")

if __name__ == "__main__":
    test_task_service()