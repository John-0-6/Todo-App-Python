# Todo App (Python OOP Console Project)

A **console-based Todo Application** built in **Python** using Object-Oriented Programming (OOP).  
This system allows users to manage tasks, mark them as done or not done, and organize their daily workflow.

---

## Features

- Add new **tasks**
- Delete existing **tasks**
- View all tasks with status
- Mark tasks as **Done**
- Mark tasks as **Not Done**
- Prevent duplicate task entries
- Simple and interactive console menu

---

## OOP Concepts Used

- Classes & Objects (`Todo`, `Manager`)
- Encapsulation (task data and status handled inside class)
- Object interaction (Manager manages multiple Todo objects)
- Methods for behavior control:
  - `mark_task_done()`
  - `mark_task_not_done()`
- Separation of concerns:
  - `Todo` → task model
  - `Manager` → task logic
  - `main` → user interface
- Collections: `list` for storing tasks
- Enumeration using `enumerate()` for indexed display

---

## Technologies Used

- Python 3
- Built-in input/output (`input`, `print`)
- Object-Oriented Programming (OOP)
- Python `match-case` statement (Python 3.10+)
- Lists for data storage

---

## How It Works

1. The program starts with a **main menu system**.
2. Users can select options:
   - Add Task
   - Delete Task
   - View All Tasks
   - Mark Task as Done
   - Mark Task as Not Done
   - Exit Program

3. Each task is stored as a `Todo` object containing:
   - Task name
   - Status (`Done` / `Not Done`)

4. The `Manager` class handles all operations:
   - Adding tasks (prevents duplicates)
   - Deleting tasks
   - Updating task status
   - Displaying all tasks with index and status

---

## Usage

### 1. Clone the repository

```bash
  git clone https://github.com/John-0-6/todo-app-python.git
