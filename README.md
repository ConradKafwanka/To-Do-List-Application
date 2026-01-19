# To-Do List Application

A simple command-line to-do list application built with Python that allows you to manage your tasks efficiently.

## Description

This application provides a straightforward way to keep track of your tasks. Tasks are stored persistently in a JSON file, so your data is saved between sessions. The application features a menu-driven interface for easy navigation and includes functionality to add, delete, mark tasks as completed, and view tasks with various filters.

## Features

- **Add Tasks**: Create new tasks with descriptions
- **Delete Tasks**: Remove tasks by their unique ID
- **Mark as Done**: Mark pending tasks as completed with timestamps
- **List Tasks**: View all tasks, or filter by pending/completed status
- **Persistent Storage**: Tasks are automatically saved to a JSON file
- **User-Friendly Interface**: Menu-driven command-line interface
- **Error Handling**: Robust error handling for file operations and user input
- **Task Summary**: Displays counts of pending and completed tasks

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library modules: `json`, `os`, `datetime`, `sys`)

## Installation

1. Download or clone the repository containing `To-Do List.py`
2. Ensure Python 3.6+ is installed on your system
3. No additional installation steps are required

## Usage

1. Open a terminal/command prompt
2. Navigate to the directory containing `To-Do List.py`
3. Run the application:
   ```bash
   python "To-Do List.py"
   ```

### Menu Options

1. **Add a new task**: Enter a description for the new task
2. **List all tasks**: Display all tasks with their status
3. **List pending tasks**: Show only tasks that are not yet completed
4. **List completed tasks**: Show only tasks that have been marked as done
5. **Mark a task as done**: Mark a pending task as completed by entering its ID
6. **Delete a task**: Remove a task permanently by entering its ID
7. **Clear all tasks**: Delete all tasks (requires confirmation)
8. **Exit**: Save tasks and exit the application

### Task Management

- Tasks are assigned unique IDs automatically
- Each task has a status: "pending" or "completed"
- Completed tasks include a completion timestamp
- Tasks are displayed in a formatted table showing ID, status, description, and creation date

## File Structure

```
To-Do List Application/
├── To-Do List.py          # Main application script
├── todo_list.json         # Task data storage (created automatically)
└── README.md             # This file
```

## Data Storage

Tasks are stored in `todo_list.json` in the following format:

```json
[
  {
    "id": 1,
    "description": "Sample task",
    "status": "pending",
    "created_at": "2024-01-12 10:30:00",
    "completed_at": null
  }
]
```

## Error Handling

The application includes comprehensive error handling for:
- File I/O operations
- Invalid user input
- Corrupted JSON files
- Keyboard interrupts (graceful exit with data saving)

## Contributing

Feel free to fork this project and submit pull requests with improvements or bug fixes.

## License

This project is open source and available under the MIT License.