"""
Chapter 15: Type Hints and Static Thinking

Learning Objectives
- Use type hints to express function contracts.
- Understand Optional, Union, and generics.
- Think about types to prevent bugs early.

Theory Notes
- Type hints are for humans and tools, not enforced at runtime.
- Optional[T] means T or None.
- Generics express "a container of something" like list[int].

Worked Examples
Example 1: Type-hinted function
# Sample output:
# 6

Example 2: Optional value
# Sample output:
# None

Common Mistakes + Debugging Tips
- Using mutable defaults (list, dict) without default_factory.
- Misunderstanding Optional: it allows None; check before use.

Mini-Project: Typed Address Book
Specs
- Define a Person type with name/email.
- Store in a list and search by name.
Solution included below.
"""

from dataclasses import dataclass
from typing import Optional


def multiply(a: int, b: int) -> int:
    return a * b


def find_index(values: list[str], target: str) -> Optional[int]:
    for i, v in enumerate(values):
        if v == target:
            return i
    return None


@dataclass
class Person:
    name: str
    email: str


def mini_project_address_book() -> None:
    people = [
        Person("Ada", "ada@example.com"),
        Person("Alan", "alan@example.com"),
    ]

    name = input("Search name: ")
    match = next((p for p in people if p.name == name), None)
    if match:
        print(match.email)
    else:
        print("Not found")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Add type hints to a function add(a,b).
# 2) [Easy] Use Optional[int] for a function that might return None.
# 3) [Easy] Annotate a list of strings.
# 4) [Medium] Use Union[str, int] for a variable.
# 5) [Medium] Create a dataclass with typed fields.
# 6) [Medium] Write a function that returns list[int].
# 7) [Hard] Use a generic function with TypeVar.
# 8) [Hard] Explain the benefit of type hints in a comment.
# 9) [Hard] Write a function that accepts Callable.
# 10) [Hard] Validate types at runtime with isinstance.


# Solutions

def solution_p1(a: int, b: int) -> int:
    return a + b


def solution_p2(values: list[int], target: int) -> Optional[int]:
    for v in values:
        if v == target:
            return v
    return None


def solution_p3() -> None:
    names: list[str] = ["Ada", "Alan"]
    print(names)


def solution_p4() -> None:
    from typing import Union

    value: Union[str, int] = "hello"
    print(value)


def solution_p5() -> None:
    @dataclass
    class Book:
        title: str
        pages: int

    print(Book("Python", 300))


def solution_p6() -> list[int]:
    return [1, 2, 3]


def solution_p7() -> None:
    from typing import TypeVar

    T = TypeVar("T")

    def first(items: list[T]) -> T:
        return items[0]

    print(first([1, 2, 3]))


def solution_p8() -> None:
    # Type hints clarify intent and help tools catch errors early.
    print("Type hints clarify intent and help tools catch errors early.")


def solution_p9() -> None:
    from typing import Callable

    def apply(f: Callable[[int], int], x: int) -> int:
        return f(x)

    print(apply(lambda n: n * 2, 5))


def solution_p10() -> None:
    value = 10
    if isinstance(value, int):
        print("int")


def run_demos() -> None:
    print(multiply(2, 3))
    print(find_index(["a", "b", "c"], "z"))


if __name__ == "__main__":
    run_demos()
    # mini_project_address_book()  # interactive
