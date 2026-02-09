"""
Chapter 02: Variables, Types, Input, and Output

Learning Objectives
- Define variables and explain name binding in Python.
- Distinguish common types: int, float, str, bool.
- Use input() and print() effectively.
- Perform type conversion safely.

Theory Notes
- A variable name is a label bound to an object in memory.
- Python is dynamically typed: the type is attached to the object, not the name.
- input() always returns a string, so you must convert for numeric math.
- Use int() for whole numbers, float() for decimals, and str() for text.

Worked Examples
Example 1: Basic variable binding
# Sample output:
# x is 10

Example 2: Input and conversion
# Sample output:
# Enter a number: 7
# Double is 14

Example 3: Boolean values
# Sample output:
# True
# False

Common Mistakes + Debugging Tips
- Forgetting to convert input to int/float before math.
- Using + with strings when you meant numeric addition.
- Shadowing built-ins (e.g., naming a variable "list" or "input").

Mini-Project: Simple Checkout
Specs
- Ask for item name, price, and quantity.
- Compute subtotal and print a formatted receipt.
- Use float for price and int for quantity.
Solution included below.
"""


def example_variables() -> None:
    x = 10
    print(f"x is {x}")


def example_input_conversion() -> None:
    raw = input("Enter a number: ")
    number = int(raw)
    print(f"Double is {2 * number}")


def example_boolean() -> None:
    print(3 < 5)
    print(3 > 5)


def mini_project_checkout() -> None:
    item = input("Item name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    subtotal = price * quantity

    print("\n=== Receipt ===")
    print(f"Item     : {item}")
    print(f"Price    : ${price:.2f}")
    print(f"Quantity : {quantity}")
    print(f"Subtotal : ${subtotal:.2f}")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Create two variables: age (int) and name (str). Print them.
# 2) [Easy] Ask for a favorite color and print it in a sentence.
# 3) [Easy] Convert the string "42" to an int and print 42 + 8.
# 4) [Medium] Ask for two numbers; print their sum as an int.
# 5) [Medium] Ask for a price and quantity; compute total cost.
# 6) [Medium] Explain in a comment: what does input() return?
# 7) [Hard] Ask for a number as a string; validate that it is digits before converting.
# 8) [Hard] Ask for a temperature in Celsius and print Fahrenheit.
# 9) [Hard] Read a string and print its length.
# 10) [Hard] Ask for a boolean-like input ("yes"/"no") and convert to bool.


# Solutions

def solution_p1() -> None:
    age = 20
    name = "Ada"
    print(age, name)


def solution_p2() -> None:
    color = input("Favorite color: ")
    print(f"Your favorite color is {color}.")


def solution_p3() -> None:
    value = int("42")
    print(value + 8)


def solution_p4() -> None:
    a = int(input("A: "))
    b = int(input("B: "))
    print(a + b)


def solution_p5() -> None:
    price = float(input("Price: "))
    qty = int(input("Quantity: "))
    print(f"Total cost: {price * qty:.2f}")


def solution_p6() -> None:
    # input() always returns a string; convert it for numeric math.
    print("input() returns a string; convert with int() or float().")


def solution_p7() -> None:
    s = input("Number: ")
    if s.isdigit():
        print(int(s))
    else:
        print("Not a valid whole number")


def solution_p8() -> None:
    c = float(input("Celsius: "))
    f = c * 9 / 5 + 32
    print(f"Fahrenheit: {f:.1f}")


def solution_p9() -> None:
    s = input("Text: ")
    print(len(s))


def solution_p10() -> None:
    s = input("Yes or no: ").strip().lower()
    is_yes = s in {"yes", "y", "true", "t"}
    print(is_yes)


def run_demos() -> None:
    example_variables()
    example_boolean()
    # example_input_conversion()  # interactive


if __name__ == "__main__":
    run_demos()
    # mini_project_checkout()  # interactive
