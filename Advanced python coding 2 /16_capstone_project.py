"""
Chapter 16: Final Capstone Project (Full Solution Included)

Project: Personal Study Planner

Learning Objectives
- Combine functions, data structures, file I/O, and error handling.
- Use OOP or structured functions to manage state.
- Build a complete CLI application.

Theory Notes
- Large programs stay manageable when data and behavior are separated.
- Use small functions with clear inputs and outputs.
- Persisting data to files turns a script into a reusable tool.

Specs
1) Create a menu-driven program to manage study tasks.
2) Each task has: title, subject, estimated minutes, completed (bool).
3) User can:
   - Add a task
   - List tasks
   - Mark complete
   - Save tasks to a file
   - Load tasks from a file
   - Exit
4) Use clear function decomposition and docstrings.
5) Store tasks in a list of dictionaries (or a dataclass).
6) Use a simple text file format (CSV-like).

Worked Example
- Add a task and list it.
# Sample output:
# 1. [Todo] Read Chapter 3 (Python) - 45 min

Common Mistakes + Debugging Tips
- Forgetting to save after adding tasks (data disappears after exit).
- Breaking the file format by adding extra commas in fields.
- Not validating input before converting to int.

Mini-Project Solution (Full Capstone)
"""

from dataclasses import dataclass
from typing import List


@dataclass
class Task:
    title: str
    subject: str
    minutes: int
    completed: bool = False


def parse_task(line: str) -> Task:
    parts = line.strip().split(",")
    if len(parts) != 4:
        raise ValueError("Invalid task line")
    title, subject, minutes_str, completed_str = parts
    return Task(title, subject, int(minutes_str), completed_str == "True")


def task_to_line(task: Task) -> str:
    return f"{task.title},{task.subject},{task.minutes},{task.completed}"


def add_task(tasks: List[Task]) -> None:
    title = input("Title: ").strip()
    subject = input("Subject: ").strip()
    minutes = int(input("Estimated minutes: "))
    tasks.append(Task(title, subject, minutes))


def list_tasks(tasks: List[Task]) -> None:
    if not tasks:
        print("No tasks.")
        return
    for i, task in enumerate(tasks, start=1):
        status = "Done" if task.completed else "Todo"
        print(f"{i}. [{status}] {task.title} ({task.subject}) - {task.minutes} min")


def mark_complete(tasks: List[Task]) -> None:
    list_tasks(tasks)
    if not tasks:
        return
    idx = int(input("Task number to mark complete: "))
    if 1 <= idx <= len(tasks):
        tasks[idx - 1].completed = True
    else:
        print("Invalid task number")


def save_tasks(tasks: List[Task], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task_to_line(task) + "\n")
    print("Saved.")


def load_tasks(path: str) -> List[Task]:
    tasks: List[Task] = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    tasks.append(parse_task(line))
    except FileNotFoundError:
        print("File not found, starting new list.")
    return tasks


def main() -> None:
    tasks: List[Task] = []
    path = "tasks.txt"

    while True:
        print("\n=== Study Planner ===")
        print("1) Add task")
        print("2) List tasks")
        print("3) Mark complete")
        print("4) Save tasks")
        print("5) Load tasks")
        print("6) Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_complete(tasks)
        elif choice == "4":
            save_tasks(tasks, path)
        elif choice == "5":
            tasks = load_tasks(path)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Add a "priority" field to Task.
# 2) [Easy] Sort tasks by subject.
# 3) [Easy] Print total estimated minutes for all tasks.
# 4) [Medium] Add a feature to delete a task.
# 5) [Medium] Add a feature to edit a task.
# 6) [Medium] Save tasks in JSON (use json module).
# 7) [Hard] Add due dates and filter by due date.
# 8) [Hard] Add a search function by keyword.
# 9) [Hard] Add statistics (percent complete).
# 10) [Hard] Build tests for core functions.


# Solutions (Sketch)

def solution_p1() -> None:
    # Add priority: int field in Task and update parse/save.
    print("Add priority to Task and include it in parse/save.")


def solution_p2(tasks: List[Task]) -> List[Task]:
    return sorted(tasks, key=lambda t: t.subject)


def solution_p3(tasks: List[Task]) -> int:
    return sum(t.minutes for t in tasks)


def solution_p4() -> None:
    # Delete feature: list tasks and remove selected index.
    print("Implement delete by popping tasks[idx - 1].")


def solution_p5() -> None:
    # Edit feature: select a task and update fields.
    print("Implement edit by re-asking fields and updating Task attributes.")


def solution_p6(tasks: List[Task]) -> None:
    import json

    with open("tasks.json", "w", encoding="utf-8") as f:
        json.dump([task.__dict__ for task in tasks], f, indent=2)


def solution_p7() -> None:
    # Add a due date field and filter with datetime.
    print("Add due_date to Task and compare with datetime.date today.")


def solution_p8(tasks: List[Task], keyword: str) -> List[Task]:
    return [t for t in tasks if keyword.lower() in t.title.lower()]


def solution_p9(tasks: List[Task]) -> float:
    if not tasks:
        return 0.0
    completed = sum(1 for t in tasks if t.completed)
    return completed / len(tasks) * 100


def solution_p10() -> None:
    # Write unittest cases for parse_task, task_to_line, and add_task.
    print("Use unittest to check parsing and saving round-trips.")


if __name__ == "__main__":
    main()
