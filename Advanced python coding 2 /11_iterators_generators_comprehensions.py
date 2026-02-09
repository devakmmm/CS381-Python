"""
Chapter 11: Iterators, Generators, and Comprehensions

Learning Objectives
- Explain iterables and iterators.
- Write generator functions with yield.
- Use list/dict/set comprehensions effectively.
- Understand lazy evaluation benefits.

Theory Notes
- An iterable can be looped over; an iterator produces values one at a time.
- Generators save memory by yielding values lazily.
- Comprehensions are concise loops for building new collections.

Worked Examples
Example 1: Generator for squares
# Sample output:
# 0 1 4 9 16

Example 2: List comprehension
# Sample output:
# [0, 2, 4, 6, 8]

Common Mistakes + Debugging Tips
- Consuming a generator twice (it is exhausted).
- Overusing complex comprehensions that hurt readability.

Mini-Project: Log File Line Filter
Specs
- Generate only lines that contain a keyword.
- Use a generator to stream large files.
Solution included below.
"""

from typing import Generator, Iterable, List


def square_generator(n: int) -> Generator[int, None, None]:
    """Yield squares from 0 to n-1."""
    for i in range(n):
        yield i * i


def even_list(n: int) -> List[int]:
    return [i for i in range(n) if i % 2 == 0]


def filter_lines(lines: Iterable[str], keyword: str) -> Generator[str, None, None]:
    for line in lines:
        if keyword in line:
            yield line


def mini_project_line_filter(path: str, keyword: str) -> None:
    with open(path, "r", encoding="utf-8") as f:
        for line in filter_lines(f, keyword):
            print(line.rstrip())


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Create a list comprehension of squares 1..5.
# 2) [Easy] Convert a list to an iterator and get next() twice.
# 3) [Easy] Create a generator that yields 1..3.
# 4) [Medium] Use a dict comprehension to map numbers to squares.
# 5) [Medium] Use a set comprehension to get unique first letters of words.
# 6) [Medium] Write a generator for Fibonacci numbers up to n terms.
# 7) [Hard] Implement a custom iterator class.
# 8) [Hard] Use itertools.islice to take first 5 from an infinite generator.
# 9) [Hard] Build a generator pipeline to process strings (strip, lower, filter).
# 10) [Hard] Explain lazy evaluation in a comment with an example.


# Solutions

def solution_p1() -> List[int]:
    return [i * i for i in range(1, 6)]


def solution_p2() -> None:
    it = iter([10, 20, 30])
    print(next(it))
    print(next(it))


def solution_p3() -> Generator[int, None, None]:
    def gen() -> Generator[int, None, None]:
        for i in range(1, 4):
            yield i
    return gen()


def solution_p4() -> dict[int, int]:
    return {i: i * i for i in range(5)}


def solution_p5(words: List[str]) -> set[str]:
    return {w[0].lower() for w in words if w}


def solution_p6(n: int) -> List[int]:
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


def solution_p7() -> None:
    class CountDown:
        def __init__(self, start: int) -> None:
            self.current = start

        def __iter__(self):
            return self

        def __next__(self):
            if self.current <= 0:
                raise StopIteration
            val = self.current
            self.current -= 1
            return val

    for n in CountDown(3):
        print(n)


def solution_p8() -> None:
    import itertools

    def infinite() -> Generator[int, None, None]:
        i = 0
        while True:
            yield i
            i += 1

    print(list(itertools.islice(infinite(), 5)))


def solution_p9(lines: Iterable[str]) -> List[str]:
    return [line.strip().lower() for line in lines if line.strip()]


def solution_p10() -> None:
    # Lazy evaluation means values are computed only when needed.
    # A generator yields one value at a time instead of building a full list.
    print("Lazy evaluation computes values only when requested (e.g., generators).")


def run_demos() -> None:
    print(list(square_generator(5)))
    print(even_list(10))


if __name__ == "__main__":
    run_demos()
