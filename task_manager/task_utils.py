
from .validation import (
    validate_task_title,
    validate_due_date,
    validate_task_description
)

tasks = []


def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        print("Invalid task number")
        return

    if tasks[index]["completed"]:
        print("Task is already completed.")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        (index, task)
        for index, task in enumerate(tasks)
        if not task["completed"]
    ]

    if not pending_tasks:
        print("There are no pending tasks.")
        return

    print("\nPending Tasks:")

    for index, task in pending_tasks:
        print(f"\nTask {index + 1}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")


def calculate_progress(tasks=tasks):
    if not tasks:
        progress = 0
    else:
        completed_tasks = sum(
            1 for task in tasks
            if task["completed"]
        )

        progress = (completed_tasks / len(tasks)) * 100

    return progress
