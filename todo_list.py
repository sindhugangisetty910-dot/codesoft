import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def view_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    done_count = sum(1 for task in tasks if task["done"])
    print(f"\n--- Your Tasks ({done_count}/{len(tasks)} completed) ---")
    for index, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"{index}. [{status}] {task['title']}")


def get_task_index(tasks, action):
    if not tasks:
        print("\nNo tasks available.")
        return None

    view_tasks(tasks)
    try:
        num = int(input(f"\nEnter task number to {action}: ").strip())
        if 1 <= num <= len(tasks):
            return num - 1
        print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
    return None


def add_task(tasks):
    title = input("Enter new task: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"Added: '{title}'")


def update_task(tasks):
    index = get_task_index(tasks, "update")
    if index is None:
        return
    new_title = input("Enter updated task title: ").strip()
    if not new_title:
        print("Task title cannot be empty.")
        return
    old_title = tasks[index]["title"]
    tasks[index]["title"] = new_title
    save_tasks(tasks)
    print(f"Updated '{old_title}' -> '{new_title}'")


def toggle_task(tasks):
    index = get_task_index(tasks, "mark done/undone")
    if index is None:
        return
    tasks[index]["done"] = not tasks[index]["done"]
    save_tasks(tasks)
    state = "completed" if tasks[index]["done"] else "pending"
    print(f"Marked '{tasks[index]['title']}' as {state}.")


def delete_task(tasks):
    index = get_task_index(tasks, "delete")
    if index is None:
        return
    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f"Deleted: '{removed['title']}'")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. View tasks")
        print("2. Add task")
        print("3. Update task")
        print("4. Mark task done/undone")
        print("5. Delete task")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            toggle_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()