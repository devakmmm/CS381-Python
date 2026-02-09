"""
Chapter 04: Control Flow with if, for, and while

Learning Objectives
- Use if/elif/else to make decisions.
- Explain for loops, range(), and loop variables.
- Use while loops for sentinel-controlled repetition.
- Trace loop execution step-by-step.

Theory Notes
- Control flow decides which statements execute and how often.
- for loops iterate over a sequence (like range).
- while loops repeat while a condition is True.
- Tracing loops: list each iteration with the current variable value.

Handout Answers (Relevant)
D) For loop: how it works, what range(5) does, what i is.
- A for loop runs once per item in a sequence.
- range(5) produces 0,1,2,3,4 (five numbers, stop is exclusive).
- i is the loop variable; it takes each value from the sequence.

L) Explain the provided sum program with while loop and sentinel 'done'.
- Sentinel means a special input value (like "done") that ends the loop.
- We read input, check for sentinel, then update the sum.

Improve it: validate inputs, allow floats, allow multiple operations, handle errors,
include a loop menu and clean exit.

Worked Examples
Example 1: Simple for loop
# Sample output:
# i is 0
# i is 1
# i is 2
# i is 3
# i is 4

Example 2: Step-by-step trace
for i in range(3):
    total += i
Trace:
- start total = 0
- i = 0 -> total = 0
- i = 1 -> total = 1
- i = 2 -> total = 3

Common Mistakes + Debugging Tips
- Off-by-one errors with range(stop) (stop is excluded).
- Infinite loops in while (condition never changes).
- Confusing = (assignment) with == (comparison).

Mini-Project: Number Guessing Game
Specs
- Pick a secret number 1..20.
- Ask user to guess until correct.
- Give "too high/too low" feedback.
Solution included below.
"""

import random


def example_for_loop() -> None:
    for i in range(5):
        print(f"i is {i}")


def example_step_trace() -> None:
    total = 0
    for i in range(3):
        total += i
        print(f"i={i}, total={total}")


def sum_program_sentinel() -> None:
    """Original idea: sum numbers until user types 'done'."""
    total = 0
    while True:
        user = input("Enter a number or 'done': ").strip().lower()
        if user == "done":
            break
        if user.lstrip("-").isdigit():
            total += int(user)
        else:
            print("Please enter a valid integer or 'done'.")
    print(f"Total: {total}")


def improved_calculator_menu() -> None:
    """Improved loop: validates inputs, supports floats, multiple operations."""
    def read_number(prompt: str) -> float:
        while True:
            raw = input(prompt).strip()
            if raw.lower() == "done":
                raise ValueError("User requested exit")
            try:
                return float(raw)
            except ValueError:
                print("Please enter a valid number or type 'done' to exit.")

    operations = {
        "1": ("Sum", lambda a, b: a + b),
        "2": ("Difference", lambda a, b: a - b),
        "3": ("Product", lambda a, b: a * b),
        "4": ("Quotient", lambda a, b: a / b),
    }

    while True:
        print("\n=== Calculator Menu ===")
        print("1) Sum")
        print("2) Difference")
        print("3) Product")
        print("4) Quotient")
        print("5) Exit")
        choice = input("Choose: ").strip()

        if choice == "5":
            print("Goodbye!")
            break
        if choice not in operations:
            print("Invalid choice.")
            continue

        try:
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            name, func = operations[choice]
            result = func(a, b)
            print(f"{name}: {result}")
        except ZeroDivisionError:
            print("Cannot divide by zero.")
        except ValueError:
            print("Exiting calculator by request.")
            break


def mini_project_guessing_game() -> None:
    secret = random.randint(1, 20)
    guesses = 0
    while True:
        guess = int(input("Guess (1-20): "))
        guesses += 1
        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print(f"Correct! You got it in {guesses} guesses.")
            break


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Use a for loop to print numbers 1..10.
# 2) [Easy] Use range(5) and print each i.
# 3) [Easy] Use if/else to print "even" or "odd" for a number.
# 4) [Medium] Sum numbers from 1 to n using a for loop.
# 5) [Medium] Use while loop to count down from 10 to 1.
# 6) [Medium] Ask for a password until correct; then print "Welcome".
# 7) [Hard] Print a multiplication table (1..5) using nested loops.
# 8) [Hard] Find the first number divisible by 7 and 9 under 200.
# 9) [Hard] Use a sentinel loop to read numbers and compute average.
# 10) [Hard] Simulate 100 coin flips and count heads/tails.


# Solutions

def solution_p1() -> None:
    for i in range(1, 11):
        print(i)


def solution_p2() -> None:
    for i in range(5):
        print(i)


def solution_p3() -> None:
    n = int(input("Number: "))
    print("even" if n % 2 == 0 else "odd")


def solution_p4() -> None:
    n = int(input("n: "))
    total = 0
    for i in range(1, n + 1):
        total += i
    print(total)


def solution_p5() -> None:
    n = 10
    while n >= 1:
        print(n)
        n -= 1


def solution_p6() -> None:
    password = "python"
    while True:
        user = input("Password: ")
        if user == password:
            print("Welcome")
            break


def solution_p7() -> None:
    for i in range(1, 6):
        for j in range(1, 6):
            print(i * j, end=" ")
        print()


def solution_p8() -> None:
    for n in range(1, 200):
        if n % 7 == 0 and n % 9 == 0:
            print(n)
            break


def solution_p9() -> None:
    total = 0.0
    count = 0
    while True:
        raw = input("Number or done: ").strip().lower()
        if raw == "done":
            break
        try:
            total += float(raw)
            count += 1
        except ValueError:
            print("Invalid number")
    if count:
        print(total / count)
    else:
        print("No numbers entered")


def solution_p10() -> None:
    heads = 0
    tails = 0
    for _ in range(100):
        if random.choice(["H", "T"]) == "H":
            heads += 1
        else:
            tails += 1
    print("Heads:", heads, "Tails:", tails)


def run_demos() -> None:
    example_for_loop()
    example_step_trace()
    # sum_program_sentinel()  # interactive
    # improved_calculator_menu()  # interactive


if __name__ == "__main__":
    run_demos()
    # mini_project_guessing_game()  # interactive
