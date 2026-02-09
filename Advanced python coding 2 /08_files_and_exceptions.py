"""
Chapter 08: Files and Exceptions

Learning Objectives
- Read and write text files safely.
- Use with-statement context managers.
- Handle exceptions with try/except/else/finally.
- Understand common file errors and how to debug them.

Theory Notes
- File reading is sequential; the file pointer moves forward.
- Use with open(...) to ensure files are closed.
- Exceptions represent runtime errors; handle expected ones gracefully.

Worked Examples
Example 1: Write then read a file
# Sample output:
# Wrote 3 lines
# Read back 3 lines

Example 2: Safe integer parsing
# Sample output:
# Please enter a valid integer.

Common Mistakes + Debugging Tips
- Forgetting to close a file (use with open).
- Using the wrong file path.
- Catching too broad exceptions (hides real bugs).

Mini-Project: Simple Log Analyzer
Specs
- Read a text file of numbers (one per line).
- Compute count, sum, average.
- Handle missing or invalid lines gracefully.
Solution included below.
"""

from typing import List


def write_sample_file(path: str) -> None:
    lines = ["10\n", "20\n", "30\n"]
    with open(path, "w", encoding="utf-8") as file:
        file.writelines(lines)
    print("Wrote 3 lines")


def read_sample_file(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
    print(f"Read back {len(lines)} lines")
    return lines


def safe_int_input() -> int:
    while True:
        raw = input("Enter an integer: ")
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid integer.")


def mini_project_log_analyzer(path: str) -> None:
    total = 0.0
    count = 0
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            try:
                value = float(line)
                total += value
                count += 1
            except ValueError:
                print(f"Skipping invalid line: {line}")

    if count == 0:
        print("No valid numbers found.")
    else:
        print(f"Count: {count}")
        print(f"Sum: {total}")
        print(f"Average: {total / count:.2f}")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Write a file with your name on the first line.
# 2) [Easy] Read a file and print its contents.
# 3) [Easy] Demonstrate try/except with int conversion.
# 4) [Medium] Count the number of lines in a file.
# 5) [Medium] Count words in a file.
# 6) [Medium] Append a line to an existing file.
# 7) [Hard] Read a CSV-like file and sum a numeric column.
# 8) [Hard] Write a function that safely opens a file and returns lines.
# 9) [Hard] Handle FileNotFoundError with a custom message.
# 10) [Hard] Log errors to an "errors.txt" file.


# Solutions

def solution_p1(path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write("Your Name\n")


def solution_p2(path: str) -> None:
    with open(path, "r", encoding="utf-8") as f:
        print(f.read())


def solution_p3() -> None:
    raw = input("Number: ")
    try:
        print(int(raw))
    except ValueError:
        print("Invalid")


def solution_p4(path: str) -> int:
    with open(path, "r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def solution_p5(path: str) -> int:
    with open(path, "r", encoding="utf-8") as f:
        return sum(len(line.split()) for line in f)


def solution_p6(path: str, line: str) -> None:
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def solution_p7(path: str) -> float:
    total = 0.0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(",")
            if parts and parts[-1].replace(".", "", 1).isdigit():
                total += float(parts[-1])
    return total


def solution_p8(path: str) -> List[str]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []


def solution_p9(path: str) -> None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print("File not found. Check the path.")


def solution_p10(path: str) -> None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            print(f.read())
    except Exception as exc:  # broad for demo only
        with open("errors.txt", "a", encoding="utf-8") as log:
            log.write(f"Error: {exc}\n")


def run_demos() -> None:
    path = "sample.txt"
    write_sample_file(path)
    read_sample_file(path)


if __name__ == "__main__":
    run_demos()
    # mini_project_log_analyzer("sample.txt")
