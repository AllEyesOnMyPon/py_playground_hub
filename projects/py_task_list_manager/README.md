# Task List Manager

A simple **command-line task manager** written in Python.  
It allows you to **add, remove, edit, filter, and mark tasks as done**, while storing data persistently in a JSON file.

---

## Features

- Add tasks with a **name** and **priority** (`high`, `medium`, `low`)  
- Remove tasks by ID  
- Mark tasks as done  
- Edit task priority or name  
- Display all tasks in a formatted table  
- Filter tasks by **status** (`done` or `to do`) and/or **priority**  
- Data persistence via `tasks.json` (automatically saved and loaded)

---

## Data Model

Each task is stored in `tasks.json` as an object with fields:

```json
{
  "id": "unique-task-id",
  "name": "Task description",
  "priority": "high | medium | low",
  "status": "to do | done"
}
```

---

## Installation

This project is part of the **Playground Hub** collection.

- Python 3.x

- Uses only standard libraries: `sys`, `uuid`, `json`

---

## Usage

You will see a menu with options:

1. Add task
2. Remove task
3. Mark task as done
4. Show all tasks
5. Save and exit
6. Change task priority
7. Change task name
8. Filter tasks

Follow the prompts to manage your tasks.

---

## License

MIT License