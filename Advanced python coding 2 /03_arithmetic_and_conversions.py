"""
Chapter 03: Arithmetic and Conversions

Learning Objectives
- Apply arithmetic operators (+, -, *, /, //, %, **).
- Convert between units (age, temperature) correctly.
- Distinguish integer division and float division.
- Format numeric output for clarity.

Theory Notes
- / is true division (float), // is floor division (int-like), % is remainder.
- Unit conversions are simple formulas; use parentheses for clarity.
- Always name variables clearly to avoid mixing units.

Handout Answers (Relevant)
B) Age in years → age in minutes (ignore leap years).
C) Fahrenheit → Celsius using (F - 32) * 5/9.
J) Age in years → days lived (ignore leap years).
K) Ask for two numbers and print sum, difference, product, quotient, remainder;
   explain integer vs float division.

Worked Examples
Example 1: Age in minutes
# Sample run:
# Enter age in years: 10
# Age in minutes (approx): 5256000

Example 2: Fahrenheit to Celsius
# Sample run:
# Enter Fahrenheit: 98.6
# Celsius: 37.0

Example 3: Two-number operations
# Sample run:
# Enter first number: 8
# Enter second number: 3
# Sum: 11
# Difference: 5
# Product: 24
# Quotient (float /): 2.6667
# Quotient (int //): 2
# Remainder (%): 2

Common Mistakes + Debugging Tips
- Mixing units (years vs days vs minutes).
- Using integer division when you meant true division.
- Not converting input strings to numbers.

Mini-Project: Personal Finance Snapshot
Specs
- Ask for monthly income and monthly expenses.
- Compute savings and savings rate (percentage).
- Print a formatted summary.
Solution included below.
"""


def age_years_to_minutes(years: int) -> int:
    """Convert age in years to minutes (ignoring leap years)."""
    days = years * 365
    hours = days * 24
    minutes = hours * 60
    return minutes


def age_years_to_days(years: int) -> int:
    """Convert age in years to days (ignoring leap years)."""
    return years * 365


def fahrenheit_to_celsius(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9


def two_number_operations(a: float, b: float) -> dict:
    """Return a dictionary of common operations on two numbers."""
    return {
        "sum": a + b,
        "difference": a - b,
        "product": a * b,
        "quotient_float": a / b,
        "quotient_int": a // b,
        "remainder": a % b,
    }


def mini_project_finance_snapshot() -> None:
    income = float(input("Monthly income: "))
    expenses = float(input("Monthly expenses: "))
    savings = income - expenses
    rate = (savings / income) * 100 if income != 0 else 0

    print("\n=== Finance Snapshot ===")
    print(f"Income  : ${income:.2f}")
    print(f"Expenses: ${expenses:.2f}")
    print(f"Savings : ${savings:.2f}")
    print(f"Rate    : {rate:.1f}%")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Compute 7 + 5 * 2 and explain order of operations.
# 2) [Easy] Convert 2 hours to minutes.
# 3) [Easy] Convert 3 days to hours.
# 4) [Medium] Ask for a radius and compute area of a circle (pi = 3.14159).
# 5) [Medium] Ask for a number; print its square and cube.
# 6) [Medium] Convert inches to centimeters (1 in = 2.54 cm).
# 7) [Hard] Ask for total seconds; compute hours, minutes, seconds.
# 8) [Hard] Compute average of three numbers; format to 2 decimals.
# 9) [Hard] Ask for two numbers; show / and // results with explanation.
# 10) [Hard] Write a tip calculator with percentage input.


# Solutions

def solution_p1() -> None:
    result = 7 + 5 * 2
    print(result)  # 17 because multiplication happens before addition


def solution_p2() -> None:
    hours = 2
    print(hours * 60)


def solution_p3() -> None:
    days = 3
    print(days * 24)


def solution_p4() -> None:
    r = float(input("Radius: "))
    area = 3.14159 * r * r
    print(f"Area: {area:.2f}")


def solution_p5() -> None:
    n = float(input("Number: "))
    print(n ** 2, n ** 3)


def solution_p6() -> None:
    inches = float(input("Inches: "))
    print(inches * 2.54)


def solution_p7() -> None:
    total = int(input("Total seconds: "))
    hours = total // 3600
    minutes = (total % 3600) // 60
    seconds = total % 60
    print(hours, minutes, seconds)


def solution_p8() -> None:
    a = float(input("A: "))
    b = float(input("B: "))
    c = float(input("C: "))
    avg = (a + b + c) / 3
    print(f"Average: {avg:.2f}")


def solution_p9() -> None:
    a = float(input("A: "))
    b = float(input("B: "))
    print(f"True division: {a / b}")
    print(f"Floor division: {a // b}")


def solution_p10() -> None:
    bill = float(input("Bill: "))
    tip_pct = float(input("Tip %: "))
    tip = bill * tip_pct / 100
    total = bill + tip
    print(f"Tip: {tip:.2f} Total: {total:.2f}")


def run_demos() -> None:
    print("Minutes in 10 years:", age_years_to_minutes(10))
    print("Days in 10 years:", age_years_to_days(10))
    print("98.6 F ->", round(fahrenheit_to_celsius(98.6), 1), "C")
    ops = two_number_operations(8, 3)
    print(ops)


if __name__ == "__main__":
    run_demos()
    # Uncomment for interactive demos:
    # years = int(input("Enter age in years: "))
    # print("Age in minutes (approx):", age_years_to_minutes(years))
    # f = float(input("Enter Fahrenheit: "))
    # print("Celsius:", round(fahrenheit_to_celsius(f), 1))
    # mini_project_finance_snapshot()
