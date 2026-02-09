"""
Chapter 10: OOP, Classes, and Dataclasses

Learning Objectives
- Define classes and create objects (instances).
- Use instance attributes and methods.
- Understand __init__ and self.
- Use dataclasses for concise data containers.

Theory Notes
- OOP groups data and behavior together.
- A class defines a blueprint; an instance is a concrete object.
- Dataclasses auto-generate __init__, __repr__, and comparisons.

Worked Examples
Example 1: Simple class
# Sample output:
# BankAccount(balance=150)

Example 2: Dataclass
# Sample output:
# Point(x=2, y=3)

Common Mistakes + Debugging Tips
- Forgetting self in method definitions.
- Using class variables when you meant instance variables.
- Mutability pitfalls with default list arguments.

Mini-Project: Student Record System
Specs
- Create a Student class with name and grades.
- Add method to compute average.
- Create a few students and print averages.
Solution included below.
"""

from dataclasses import dataclass
from typing import List


class BankAccount:
    """Simple bank account class."""

    def __init__(self, balance: float = 0.0) -> None:
        self.balance = balance

    def deposit(self, amount: float) -> None:
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def __repr__(self) -> str:
        return f"BankAccount(balance={self.balance})"


@dataclass
class Point:
    x: int
    y: int


def mini_project_student_records() -> None:
    class Student:
        def __init__(self, name: str, grades: List[float]) -> None:
            self.name = name
            self.grades = grades

        def average(self) -> float:
            return sum(self.grades) / len(self.grades) if self.grades else 0.0

    students = [
        Student("Ada", [90, 95, 92]),
        Student("Alan", [80, 85, 78]),
    ]
    for s in students:
        print(f"{s.name}: {s.average():.1f}")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Create a class Dog with a name attribute.
# 2) [Easy] Add a speak() method that prints "Woof".
# 3) [Easy] Create two Dog instances and print their names.
# 4) [Medium] Create a Rectangle class with area() method.
# 5) [Medium] Add __repr__ to Rectangle.
# 6) [Medium] Use @dataclass for a Book with title and author.
# 7) [Hard] Create a class with a list attribute safely (use default_factory).
# 8) [Hard] Implement a simple Counter class with increment/decrement.
# 9) [Hard] Add validation to ensure age is non-negative.
# 10) [Hard] Model a simple InventoryItem with quantity and restock method.


# Solutions

def solution_p1() -> None:
    class Dog:
        def __init__(self, name: str) -> None:
            self.name = name

    dog = Dog("Buddy")
    print(dog.name)


def solution_p2() -> None:
    class Dog:
        def __init__(self, name: str) -> None:
            self.name = name

        def speak(self) -> None:
            print("Woof")

    Dog("Rex").speak()


def solution_p3() -> None:
    class Dog:
        def __init__(self, name: str) -> None:
            self.name = name

    d1 = Dog("Rex")
    d2 = Dog("Luna")
    print(d1.name, d2.name)


def solution_p4() -> None:
    class Rectangle:
        def __init__(self, w: float, h: float) -> None:
            self.w = w
            self.h = h

        def area(self) -> float:
            return self.w * self.h

    print(Rectangle(3, 4).area())


def solution_p5() -> None:
    class Rectangle:
        def __init__(self, w: float, h: float) -> None:
            self.w = w
            self.h = h

        def __repr__(self) -> str:
            return f"Rectangle({self.w}, {self.h})"

    print(Rectangle(3, 4))


def solution_p6() -> None:
    @dataclass
    class Book:
        title: str
        author: str

    print(Book("Python 101", "Ada"))


def solution_p7() -> None:
    from dataclasses import field

    @dataclass
    class Team:
        name: str
        members: List[str] = field(default_factory=list)

    print(Team("Red"))


def solution_p8() -> None:
    class Counter:
        def __init__(self) -> None:
            self.value = 0

        def increment(self) -> None:
            self.value += 1

        def decrement(self) -> None:
            self.value -= 1

    c = Counter()
    c.increment()
    c.decrement()
    print(c.value)


def solution_p9() -> None:
    class Person:
        def __init__(self, age: int) -> None:
            if age < 0:
                raise ValueError("Age must be non-negative")
            self.age = age

    print(Person(10).age)


def solution_p10() -> None:
    class InventoryItem:
        def __init__(self, name: str, quantity: int) -> None:
            self.name = name
            self.quantity = quantity

        def restock(self, amount: int) -> None:
            self.quantity += amount

    item = InventoryItem("Pens", 5)
    item.restock(10)
    print(item.quantity)


def run_demos() -> None:
    account = BankAccount(100)
    account.deposit(50)
    print(account)
    print(Point(2, 3))


if __name__ == "__main__":
    run_demos()
    # mini_project_student_records()  # interactive but safe
