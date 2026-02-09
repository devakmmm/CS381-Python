"""
Chapter 07: Lists, Tuples, Sets, and Dictionaries

Learning Objectives
- Use lists for ordered, mutable collections.
- Use tuples for fixed, immutable groupings.
- Use sets for uniqueness and membership checks.
- Use dictionaries for key-value mapping.

Theory Notes
- Choose the right structure: list (order), set (uniqueness), dict (lookup), tuple (fixed).
- Lists are mutable: append, remove, pop.
- Dicts map keys to values; keys must be hashable.

Worked Examples
Example 1: List operations
# Sample output:
# [1, 2, 3, 4]

Example 2: Dict lookup
# Sample output:
# Ada is 20

Common Mistakes + Debugging Tips
- Modifying a list while iterating over it.
- Using unhashable types (like list) as dict keys.
- Expecting sets to preserve order.

Mini-Project: Simple Gradebook
Specs
- Store student names and scores in a dict.
- Compute class average.
- Print highest score and student.
Solution included below.
"""

from typing import Dict, List


def example_list_ops() -> None:
    numbers = [1, 2, 3]
    numbers.append(4)
    print(numbers)


def example_dict_lookup() -> None:
    ages = {"Ada": 20, "Alan": 21}
    print(f"Ada is {ages['Ada']}")


def mini_project_gradebook() -> None:
    scores: Dict[str, int] = {}
    while True:
        name = input("Student name (or done): ").strip()
        if name.lower() == "done":
            break
        score = int(input("Score: "))
        scores[name] = score

    if not scores:
        print("No scores entered")
        return

    avg = sum(scores.values()) / len(scores)
    top_student = max(scores, key=scores.get)
    print(f"Average: {avg:.1f}")
    print(f"Top: {top_student} ({scores[top_student]})")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Create a list of 5 numbers and print it.
# 2) [Easy] Add a number to the end of a list.
# 3) [Easy] Create a tuple with 3 items and print it.
# 4) [Medium] Use a set to remove duplicates from a list.
# 5) [Medium] Create a dict of 3 key-value pairs and print one value.
# 6) [Medium] Count word frequencies in a list of words.
# 7) [Hard] Reverse a list without using reverse().
# 8) [Hard] Merge two dicts (second overrides first).
# 9) [Hard] Find the intersection of two sets.
# 10) [Hard] Build a simple phonebook lookup function.


# Solutions

def solution_p1() -> None:
    nums = [1, 2, 3, 4, 5]
    print(nums)


def solution_p2() -> None:
    nums = [1, 2]
    nums.append(3)
    print(nums)


def solution_p3() -> None:
    t = ("a", "b", "c")
    print(t)


def solution_p4() -> None:
    nums = [1, 2, 2, 3, 3]
    unique = list(set(nums))
    print(unique)


def solution_p5() -> None:
    d = {"a": 1, "b": 2, "c": 3}
    print(d["b"])


def solution_p6(words: List[str]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts


def solution_p7(values: List[int]) -> List[int]:
    return values[::-1]


def solution_p8(a: Dict[str, int], b: Dict[str, int]) -> Dict[str, int]:
    merged = a.copy()
    merged.update(b)
    return merged


def solution_p9(a: set[int], b: set[int]) -> set[int]:
    return a & b


def solution_p10(phonebook: Dict[str, str], name: str) -> str:
    return phonebook.get(name, "Not found")


def run_demos() -> None:
    example_list_ops()
    example_dict_lookup()


if __name__ == "__main__":
    run_demos()
    # mini_project_gradebook()  # interactive
