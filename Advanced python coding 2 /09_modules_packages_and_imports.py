"""
Chapter 09: Modules, Packages, and Imports

Learning Objectives
- Explain what a module is and how Python imports work.
- Use standard library modules (math, random, datetime, pathlib).
- Understand __name__ == "__main__" for script execution.
- Organize code into reusable modules.

Theory Notes
- A module is a Python file; a package is a folder with __init__.py.
- Python searches for modules using sys.path.
- Importing runs top-level code in the module once.

Worked Examples
Example 1: Using the math module
# Sample output:
# 3.0

Example 2: Random choice
# Sample output:
# You flipped: H

Common Mistakes + Debugging Tips
- Naming your file the same as a standard library module (e.g., math.py).
- Circular imports between modules.
- Forgetting to use the main guard.

Mini-Project: Random Quote Picker
Specs
- Store a list of quotes.
- Randomly select one and print it.
- Use the random module.
Solution included below.
"""

import math
import random
from datetime import date
from pathlib import Path


def example_math() -> None:
    print(math.sqrt(9))


def example_random() -> None:
    print(f"You flipped: {random.choice(['H', 'T'])}")


def example_datetime() -> None:
    today = date.today()
    print("Today is", today)


def example_pathlib() -> None:
    path = Path(".")
    print("Current folder:", path.resolve())


def mini_project_quote_picker() -> None:
    quotes = [
        "Simplicity is the soul of efficiency.",
        "Programs must be written for people to read.",
        "Make it work, then make it right, then make it fast.",
    ]
    print(random.choice(quotes))


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Import math and print math.pi.
# 2) [Easy] Use random.randint to simulate a die roll (1-6).
# 3) [Easy] Print today's date using datetime.
# 4) [Medium] Use pathlib to list all .py files in the current folder.
# 5) [Medium] Explain in a comment what __name__ == "__main__" means.
# 6) [Medium] Write a small function and call it from main.
# 7) [Hard] Create a tiny module file and import it (optional extension).
# 8) [Hard] Use random.seed to make results reproducible.
# 9) [Hard] Use math to compute the hypotenuse of a right triangle.
# 10) [Hard] Create a package-like folder with __init__.py (conceptual).


# Solutions

def solution_p1() -> None:
    print(math.pi)


def solution_p2() -> None:
    print(random.randint(1, 6))


def solution_p3() -> None:
    print(date.today())


def solution_p4() -> None:
    py_files = list(Path(".").glob("*.py"))
    print(py_files)


def solution_p5() -> None:
    # It means: run the code only when the file is executed directly, not imported.
    print("The main guard prevents code from running on import.")


def solution_p6() -> None:
    def hello() -> None:
        print("Hello")
    hello()


def solution_p7() -> None:
    # Extension exercise: create helper.py with a function, then import it.
    print("Create helper.py with a function, then: import helper; helper.func()")


def solution_p8() -> None:
    random.seed(42)
    print(random.randint(1, 6))


def solution_p9() -> None:
    a = 3
    b = 4
    c = math.sqrt(a * a + b * b)
    print(c)


def solution_p10() -> None:
    # Conceptual: a package is a folder with __init__.py and modules inside.
    print("A package is a folder with __init__.py that contains modules.")


def run_demos() -> None:
    example_math()
    example_random()
    example_datetime()
    example_pathlib()


if __name__ == "__main__":
    run_demos()
    # mini_project_quote_picker()
