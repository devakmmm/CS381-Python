"""
Chapter 06: Strings and Formatting

Learning Objectives
- Understand strings as sequences of characters.
- Use indexing, slicing, and common string methods.
- Format output with f-strings and format specifications.
- Avoid common pitfalls with strings and immutability.

Theory Notes
- Strings are immutable: operations create new strings.
- Indexing starts at 0; negative indices count from the end.
- f-strings allow inline expressions: f"{value:.2f}".

Worked Examples
Example 1: Slicing
# Sample output:
# "Python" -> "Pyt"

Example 2: Formatting money
# Sample output:
# $12.50

Common Mistakes + Debugging Tips
- Forgetting that strings are immutable.
- Off-by-one errors in slicing.
- Mixing up .upper() and .lower() during comparisons.

Mini-Project: Username Generator
Specs
- Ask for first and last name.
- Create a username: first initial + last name + last 2 digits of birth year.
- Print the username in lowercase.
Solution included below.
"""

from typing import List


def example_slicing() -> None:
    word = "Python"
    print(word[:3])  # Pyt


def example_formatting() -> None:
    price = 12.5
    print(f"${price:.2f}")


def mini_project_username() -> None:
    first = input("First name: ").strip()
    last = input("Last name: ").strip()
    year = input("Birth year (YYYY): ").strip()
    username = f"{first[0]}{last}{year[-2:]}".lower()
    print("Username:", username)


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Print the first and last character of a string.
# 2) [Easy] Convert a sentence to uppercase.
# 3) [Easy] Use f-string to print "I have 3 apples".
# 4) [Medium] Count vowels in a string.
# 5) [Medium] Replace spaces with hyphens in a phrase.
# 6) [Medium] Check if a string is a palindrome.
# 7) [Hard] Format a table with aligned columns (name, score).
# 8) [Hard] Extract the domain from an email address.
# 9) [Hard] Title-case a sentence (first letter of each word).
# 10) [Hard] Compress repeated characters ("aaabb" -> "a3b2").


# Solutions

def solution_p1(text: str) -> str:
    return f"{text[0]}{text[-1]}"


def solution_p2(sentence: str) -> str:
    return sentence.upper()


def solution_p3() -> None:
    apples = 3
    print(f"I have {apples} apples")


def solution_p4(text: str) -> int:
    vowels = "aeiou"
    return sum(1 for ch in text.lower() if ch in vowels)


def solution_p5(phrase: str) -> str:
    return phrase.replace(" ", "-")


def solution_p6(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def solution_p7(rows: List[tuple[str, int]]) -> None:
    print(f"{'Name':<10} {'Score':>5}")
    for name, score in rows:
        print(f"{name:<10} {score:>5}")


def solution_p8(email: str) -> str:
    return email.split("@")[-1]


def solution_p9(sentence: str) -> str:
    return " ".join(word.capitalize() for word in sentence.split())


def solution_p10(text: str) -> str:
    if not text:
        return ""
    result = []
    current = text[0]
    count = 1
    for ch in text[1:]:
        if ch == current:
            count += 1
        else:
            result.append(f"{current}{count}")
            current = ch
            count = 1
    result.append(f"{current}{count}")
    return "".join(result)


def run_demos() -> None:
    example_slicing()
    example_formatting()


if __name__ == "__main__":
    run_demos()
    # mini_project_username()  # interactive
