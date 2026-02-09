"""
Chapter 05: Functions and Decomposition

Learning Objectives
- Define and call functions with parameters and return values.
- Explain scope and local vs global variables.
- Decompose a problem into small, testable functions.
- Start using type hints for clearer interfaces.

Theory Notes
- Functions are named blocks of code that encapsulate a task.
- Parameters are inputs; return values are outputs.
- Decomposition reduces complexity: each function should do one job.
- Type hints are optional but improve readability and tooling.

Worked Examples
Example 1: Add two numbers
# Sample output:
# 7

Example 2: Convert miles to kilometers
# Sample output:
# 8.05

Common Mistakes + Debugging Tips
- Forgetting to return a value (returns None by default).
- Relying on global variables instead of parameters.
- Misunderstanding scope (local variables don't exist outside the function).

Mini-Project: Restaurant Tip Calculator (Function Decomposition)
Specs
- read_bill() returns the bill amount.
- compute_tip(bill, percent) returns tip amount.
- print_summary(bill, tip) prints results.
Solution included below.
"""

from typing import Tuple


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    return miles * 1.60934


def read_bill() -> float:
    """Read bill amount from user input."""
    return float(input("Bill amount: "))


def compute_tip(bill: float, percent: float) -> float:
    """Compute tip amount from bill and percent."""
    return bill * percent / 100


def print_summary(bill: float, tip: float) -> None:
    """Print a formatted summary of bill and tip."""
    total = bill + tip
    print(f"Bill: ${bill:.2f}")
    print(f"Tip : ${tip:.2f}")
    print(f"Total: ${total:.2f}")


def mini_project_tip_calculator() -> None:
    bill = read_bill()
    percent = float(input("Tip percent: "))
    tip = compute_tip(bill, percent)
    print_summary(bill, tip)


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Write a function square(n) that returns n*n.
# 2) [Easy] Write a function greet(name) that prints a greeting.
# 3) [Easy] Write a function is_even(n) that returns True if even.
# 4) [Medium] Write a function max_of_three(a,b,c).
# 5) [Medium] Write a function area_rectangle(w,h).
# 6) [Medium] Write a function to convert Celsius to Fahrenheit.
# 7) [Hard] Write a function that returns both min and max of a list.
# 8) [Hard] Write a function that counts vowels in a string.
# 9) [Hard] Write a function that returns the factorial of n.
# 10) [Hard] Use functions to compute total cost with tax and tip.


# Solutions

def solution_p1(n: int) -> int:
    return n * n


def solution_p2(name: str) -> None:
    print(f"Hello, {name}!")


def solution_p3(n: int) -> bool:
    return n % 2 == 0


def solution_p4(a: int, b: int, c: int) -> int:
    return max(a, b, c)


def solution_p5(w: float, h: float) -> float:
    return w * h


def solution_p6(c: float) -> float:
    return c * 9 / 5 + 32


def solution_p7(values: list[int]) -> Tuple[int, int]:
    return min(values), max(values)


def solution_p8(text: str) -> int:
    vowels = "aeiou"
    return sum(1 for ch in text.lower() if ch in vowels)


def solution_p9(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def solution_p10(cost: float, tax_rate: float, tip_rate: float) -> float:
    taxed = cost * (1 + tax_rate)
    tipped = taxed * (1 + tip_rate)
    return tipped


def run_demos() -> None:
    print(add(3, 4))
    print(round(miles_to_km(5), 2))


if __name__ == "__main__":
    run_demos()
    # mini_project_tip_calculator()  # interactive
