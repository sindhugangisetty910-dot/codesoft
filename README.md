# CodSoft Python Programming Internship

This repository contains my completed projects for the **CodSoft Python Programming Internship** (minimum 3 tasks required for completion).

## Completed Tasks

| Task | Project | File | Description |
| :--- | :--- | :--- | :--- |
| **Task 1** | To-Do List | `todo_list.py` | Command-line task manager with local JSON persistence (`tasks.json`). |
| **Task 2** | Simple Calculator | `calculator.py` | Command-line calculator supporting basic arithmetic operations with error handling. |
| **Task 3** | Password Generator | `password_generator.py` | Cryptographically secure random password generator with customizable length and complexity. |

---

## Project Details & Features

### Task 1: To-Do List (`todo_list.py`)
- Add new tasks
- View all tasks with completion status (`[x]` / `[ ]`) and progress count
- Update existing task titles
- Mark tasks as completed or pending
- Delete tasks
- Automatically saves tasks locally in `tasks.json`

```bash
python todo_list.py
```

### Task 2: Simple Calculator (`calculator.py`)
- Accepts two numbers with input validation
- Supports Addition (`+`), Subtraction (`-`), Multiplication (`*`), and Division (`/`) via menu number (`1–4`) or symbol
- Handles division-by-zero and invalid operation errors cleanly
- Formats whole numbers neatly (e.g., `15` instead of `15.0`)
- Supports running multiple calculations in a loop

```bash
python calculator.py
```

### Task 3: Password Generator (`password_generator.py`)
- Prompts for desired password length (minimum 4 characters)
- Three complexity levels:
  1. **Simple** — letters only (uppercase + lowercase)
  2. **Medium** — letters + digits
  3. **Strong** — letters + digits + symbols
- Uses Python's `secrets` module for strong randomness
- Guarantees at least one character from each selected category
- Input validation for length, complexity, and continue (`y`/`n`) prompts

```bash
python password_generator.py
```

---

## Requirements
- **Python 3.x** (no third-party packages required — built using the Python standard library only)

## Repository Structure

```text
codesoft/
├── todo_list.py
├── calculator.py
├── password_generator.py
└── README.md
```

## How to Run Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/sindhugangisetty910-dot/codesoft.git
   cd codesoft
   ```
2. Run any task using Python:
   ```bash
   python todo_list.py
   python calculator.py
   python password_generator.py
   ```

---

## Internship Details
- **Organization:** [CodSoft](https://www.codsoft.in)
- **Domain:** Python Programming
- **Hashtag:** `#codsoft`
