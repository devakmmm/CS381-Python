"""
Chapter 01: Intro, IDLE, and First Programs

Learning Objectives
- Define what a program is and how Python executes it.
- Create and run a Python file in IDLE (and know a VS Code alternative).
- Explain the basic computer model: input, output, memory, process, control.
- Write and run a first Python program with clear output.

Theory Notes (Deep but readable)
- A program is a precise, step-by-step recipe a computer follows to solve a task.
- Python source code is read by the Python interpreter, which executes each line in order.
- Mental model (conceptual):
  * Input: data entering the program (keyboard, file, network).
  * Output: results leaving the program (screen, file, network).
  * Memory: variables stored in RAM (names on the stack pointing to objects on the heap).
  * Process: the CPU executes instructions.
  * Control: the program decides what happens next (sequence, conditionals, loops).
- Stack/Heap (conceptual):
  * Stack holds function call frames and variable names.
  * Heap holds the actual objects (strings, lists, numbers).

Handout Answers (Relevant)
A) What is a program? How to create file in IDLE? How to run with F5? Mention VS Code.
- A program is a sequence of instructions that tells a computer how to complete a task.
- IDLE steps:
  1) Open IDLE.
  2) File → New File.
  3) Type your code.
  4) File → Save (with .py extension).
  5) Run → Run Module (or press F5).
- VS Code alternative:
  1) Install VS Code and Python extension.
  2) Create a .py file, write code, and click Run or use the terminal: python file.py

I) Explain computer model: input/output/memory/process/control and Python equivalents.
- Input: input(), file reads, command-line args (sys.argv).
- Output: print(), file writes.
- Memory: variables bound to objects; lists, dicts, strings in heap.
- Process: Python interpreter executing bytecode on CPU.
- Control: if/else, loops, function calls.

Worked Examples
Example 1: First program
- Demonstrates output and the idea of sequence.
# Sample output:
# Hello, Python world!

Example 2: Input → Process → Output
- Ask for a name, greet the user.
# Sample output:
# Enter your name: Ada
# Hello, Ada!

Common Mistakes + Debugging Tips
- Forgetting to save the file before running (IDLE uses the saved file).
- Mixing tabs and spaces; stick to 4 spaces.
- Confusing the IDLE Shell (interactive) with a file (program).
- If nothing prints, check that your code is inside the main guard.

Mini-Project: "About Me" Console Card
Specs
- Ask for name, age, favorite hobby.
- Print a formatted "card" with labels.
- Use at least one blank line in the output.
Solution included below.
"""


def example_hello() -> None:
    """Simple first program."""
    print("Hello, Python world!")


def example_greet_user() -> None:
    """Input → process → output example."""
    name = input("Enter your name: ")
    print(f"Hello, {name}!")


def mini_project_about_me() -> None:
    """Mini-project solution: About Me card."""
    name = input("Name: ")
    age = input("Age: ")
    hobby = input("Favorite hobby: ")

    print("\n=== About Me ===")
    print(f"Name : {name}")
    print(f"Age  : {age}")
    print(f"Hobby: {hobby}")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Print three lines: your name, your school, your favorite food.
# 2) [Easy] Ask for a city and print "I want to visit <city>."
# 3) [Easy] What is a program? Write a 2-sentence answer in a comment.
# 4) [Medium] Ask for two words and print them on one line separated by a comma.
# 5) [Medium] Create a short script that prints a simple ASCII art smiley.
# 6) [Medium] Explain in a comment: what is input, output, and memory?
# 7) [Hard] Ask for first and last name; print last name first, then first name.
# 8) [Hard] Ask for a year and print "That was <n> years ago" using 2026.
# 9) [Hard] Print a three-line "receipt" with labels and values.
# 10) [Hard] Describe in a comment how you would debug a program that prints nothing.


# Solutions

def solution_p1() -> None:
    print("Name: Your Name")
    print("School: Your School")
    print("Food: Your Favorite Food")


def solution_p2() -> None:
    city = input("City: ")
    print(f"I want to visit {city}.")


def solution_p3() -> None:
    # A program is a sequence of instructions that tells a computer how to solve a task.
    # It is executed by an interpreter or compiler.
    print("A program is a sequence of instructions executed by a computer.")


def solution_p4() -> None:
    w1 = input("Word 1: ")
    w2 = input("Word 2: ")
    print(f"{w1}, {w2}")


def solution_p5() -> None:
    print(" : ) ")
    print("(   )")
    print(" \_/ ")


def solution_p6() -> None:
    # Input is data entering the program.
    # Output is the result leaving the program.
    # Memory stores variables and objects while the program runs.
    print("Input -> Process -> Output; memory stores variables.")


def solution_p7() -> None:
    first = input("First name: ")
    last = input("Last name: ")
    print(f"{last}, {first}")


def solution_p8() -> None:
    year = int(input("Year: "))
    print(f"That was {2026 - year} years ago")


def solution_p9() -> None:
    print("Item: Notebook")
    print("Price: $4.99")
    print("Store: Campus Shop")


def solution_p10() -> None:
    # Check that the file is saved and that code is under if __name__ == "__main__":
    # Add print statements to trace execution.
    print("Save the file, then add print tracing to find where it stops.")


def run_demos() -> None:
    """Run a couple of safe demos (non-interactive examples are preferred)."""
    example_hello()
    # Commented to avoid blocking automation; uncomment to try:
    # example_greet_user()


if __name__ == "__main__":
    run_demos()
    # Uncomment to try the mini-project interactively:
    # mini_project_about_me()
