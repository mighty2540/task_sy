# Task Management System

## Project Overview

The Task Management System is a command-line Python application that helps users organize and track their daily tasks.

Users can add tasks, mark tasks as complete, view pending tasks, and monitor their overall progress. The application uses Python functions, modules, packages, lists, and dictionaries to manage task information.

## Features

- **Add Tasks:** Create tasks with a title, description, and due date.
- **Mark Tasks as Complete:** Update the status of a task once it has been completed.
- **View Pending Tasks:** Display all tasks that are not yet completed.
- **Track Progress:** Calculate the percentage of completed tasks.
- **Input Validation:** Validate task titles, descriptions, and due dates.
- **Menu-Driven Interface:** Navigate the application using a simple command-line menu.

## Technologies Used

- Python 3
- Python datetime module

## Project Structure

```text
task_Management_Sy/
│
├── main.py
│
└── task_manager/
    ├── __init__.py
    ├── task_utils.py
    └── validation.py
```

### File Descriptions

- `main.py`: Contains the main menu and handles user interaction.
- `task_utils.py`: Contains functions for adding tasks, completing tasks, viewing pending tasks, and calculating progress.
- `validation.py`: Contains functions for validating task titles, descriptions, and due dates.
- `__init__.py`: Makes the `task_manager` directory a Python package.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/task-management-system.git
```

### 2. Navigate into the project directory

```bash
cd task-management-system
```

### 3. Run the application

```bash
python3 main.py
```

## How to Use

When you run the application, you will see the following menu:

```text
Task Management System
1. Add Task
2. Mark Task as Complete
3. View Pending Tasks
4. View Progress
5. Exit
```

Choose an option by entering the corresponding number.

### Example: Adding a Task

```text
Enter your choice (1-5): 1
Enter task title: Complete Python assignment
Enter task description: Finish the task management lab
Enter due date (YYYY-MM-DD): 2026-12-25

Task added successfully!
```

### Example: Viewing Progress

```text
Progress: 50.0%
Completed tasks: 1/2
```

## Concepts Practiced

This project demonstrates practical understanding of:

- Python functions
- Lists and dictionaries
- Conditional statements
- Loops
- Modules and packages
- Exception handling
- Input validation
- Date handling using `datetime`
- Importing functions between Python modules

## Data Storage

Tasks are stored in a list of dictionaries while the application is running.

Each task contains:

```python
{
    "title": "Complete Python assignment",
    "description": "Finish the task management lab",
    "due_date": "2026-12-25",
    "completed": False
}
```

**Note:** Task data is stored in memory and is not permanently saved. Tasks are cleared when the application exits.

## Author

Developed as part of the Moringa School Python Fundamentals coursework.