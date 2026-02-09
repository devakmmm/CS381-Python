"""
Chapter 13: Performance, Big-O, and Profiling

Learning Objectives
- Explain Big-O growth and why it matters.
- Compare common complexities (O(1), O(n), O(n^2)).
- Use timeit and cProfile for quick performance checks.
- Choose data structures for efficiency.

Theory Notes
- Big-O describes how runtime scales with input size.
- It ignores constants but captures growth trends.
- Profiling identifies the slowest parts of a program.

Worked Examples
Example 1: O(n) vs O(n^2)
# Sample output:
# Linear: 0.0001s, Quadratic: 0.01s (example timings)

Common Mistakes + Debugging Tips
- Premature optimization (optimize only after measuring).
- Misinterpreting timing noise from small inputs.

Mini-Project: Fast Membership Lookup
Specs
- Compare list vs set membership timing.
- Show why sets are faster for lookups.
Solution included below.
"""

import timeit
from typing import List


def linear_search(values: List[int], target: int) -> bool:
    for v in values:
        if v == target:
            return True
    return False


def quadratic_sum(n: int) -> int:
    total = 0
    for i in range(n):
        for j in range(n):
            total += i + j
    return total


def mini_project_membership_timing() -> None:
    values = list(range(10000))
    values_set = set(values)

    list_time = timeit.timeit(lambda: 9999 in values, number=1000)
    set_time = timeit.timeit(lambda: 9999 in values_set, number=1000)

    print(f"List membership time: {list_time:.6f}s")
    print(f"Set  membership time: {set_time:.6f}s")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Explain Big-O in your own words (comment).
# 2) [Easy] Identify complexity of a single loop over n items.
# 3) [Easy] Identify complexity of two nested loops over n items.
# 4) [Medium] Compare list vs set membership using timeit.
# 5) [Medium] Use timeit to compare string concatenation vs list join.
# 6) [Medium] Identify which is faster: sorting then binary search or linear search.
# 7) [Hard] Profile a function using cProfile.
# 8) [Hard] Optimize a slow function by caching results.
# 9) [Hard] Explain trade-offs between time and memory.
# 10) [Hard] Write a function and estimate its Big-O.


# Solutions

def solution_p1() -> None:
    # Big-O describes how runtime grows as input size grows.
    print("Big-O describes how runtime grows as input size grows.")


def solution_p2() -> str:
    return "O(n)"


def solution_p3() -> str:
    return "O(n^2)"


def solution_p4() -> None:
    values = list(range(10000))
    values_set = set(values)
    list_time = timeit.timeit(lambda: 9999 in values, number=1000)
    set_time = timeit.timeit(lambda: 9999 in values_set, number=1000)
    print(list_time, set_time)


def solution_p5() -> None:
    setup = "s = ''\nparts = ['a'] * 1000"
    t1 = timeit.timeit("for p in parts: s += p", setup=setup, number=100)
    t2 = timeit.timeit("''.join(parts)", setup=setup, number=100)
    print(t1, t2)


def solution_p6() -> None:
    # Sorting then binary search is O(n log n + log n), linear search is O(n).
    # For many searches, sorting + binary search can be better.
    print("Many searches: sort once + binary search can outperform repeated linear scans.")


def solution_p7() -> None:
    import cProfile

    def work() -> None:
        quadratic_sum(50)

    cProfile.run("work()")


def solution_p8() -> None:
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def fib(n: int) -> int:
        if n <= 1:
            return n
        return fib(n - 1) + fib(n - 2)

    print(fib(20))


def solution_p9() -> None:
    # Using a cache saves time but uses more memory.
    print("Caching trades memory for speed.")


def solution_p10() -> str:
    return "Depends on code; a single loop over n items is O(n)."


def run_demos() -> None:
    linear_time = timeit.timeit(lambda: linear_search(list(range(1000)), 999), number=100)
    quad_time = timeit.timeit(lambda: quadratic_sum(50), number=10)
    print(f"Linear: {linear_time:.6f}s, Quadratic: {quad_time:.6f}s")


if __name__ == "__main__":
    run_demos()
    # mini_project_membership_timing()
