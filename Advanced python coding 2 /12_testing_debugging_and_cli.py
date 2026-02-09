"""
Chapter 12: Testing, Debugging, and CLI Basics

Learning Objectives
- Write simple tests with assert and unittest.
- Use print-based tracing and logging for debugging.
- Create a command-line interface with argparse.

Theory Notes
- Testing verifies expected behavior and prevents regressions.
- Debugging is systematic: reproduce, isolate, fix, verify.
- CLI programs parse arguments instead of using input().

Worked Examples
Example 1: assert-based test
# Sample output:
# (no output if tests pass)

Example 2: simple argparse CLI
# Sample usage:
# python 12_testing_debugging_and_cli.py --add 2 3
# Output: 5

Common Mistakes + Debugging Tips
- Writing tests after the fact (start early).
- Confusing debugging output with program output.
- Forgetting to handle missing CLI arguments.

Mini-Project: Tiny Calculator with Tests
Specs
- Implement add, sub, mul, div.
- Write unittest cases for each.
Solution included below.
"""

import argparse
import unittest


def add(a: float, b: float) -> float:
    return a + b


def sub(a: float, b: float) -> float:
    return a - b


def mul(a: float, b: float) -> float:
    return a * b


def div(a: float, b: float) -> float:
    return a / b


class TestCalculator(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_sub(self) -> None:
        self.assertEqual(sub(5, 3), 2)

    def test_mul(self) -> None:
        self.assertEqual(mul(2, 4), 8)

    def test_div(self) -> None:
        self.assertAlmostEqual(div(10, 4), 2.5)


def run_cli() -> None:
    parser = argparse.ArgumentParser(description="Tiny calculator")
    parser.add_argument("--add", nargs=2, type=float, metavar=("A", "B"))
    parser.add_argument("--sub", nargs=2, type=float, metavar=("A", "B"))
    parser.add_argument("--mul", nargs=2, type=float, metavar=("A", "B"))
    parser.add_argument("--div", nargs=2, type=float, metavar=("A", "B"))
    args = parser.parse_args()

    if args.add:
        print(add(*args.add))
    elif args.sub:
        print(sub(*args.sub))
    elif args.mul:
        print(mul(*args.mul))
    elif args.div:
        print(div(*args.div))
    else:
        print("No operation provided. Use --help for options.")


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Write an assert test for a function double(n).
# 2) [Easy] Use print tracing inside a loop.
# 3) [Easy] Explain in a comment: what is a test case?
# 4) [Medium] Write a unittest for a function is_even.
# 5) [Medium] Add logging to a function (use print if logging is unfamiliar).
# 6) [Medium] Create a CLI flag that prints version info.
# 7) [Hard] Write a small function and test for ValueError on bad input.
# 8) [Hard] Use argparse with choices for an operation.
# 9) [Hard] Write a parameterized test manually (loop over cases).
# 10) [Hard] Explain the difference between testing and debugging.


# Solutions

def solution_p1() -> None:
    def double(n: int) -> int:
        return n * 2
    assert double(3) == 6


def solution_p2() -> None:
    total = 0
    for i in range(3):
        total += i
        print(f"i={i}, total={total}")


def solution_p3() -> None:
    # A test case is an input + expected output used to verify behavior.
    print("A test case pairs an input with an expected output.")


def solution_p4() -> None:
    def is_even(n: int) -> bool:
        return n % 2 == 0

    class TestEven(unittest.TestCase):
        def test_even(self) -> None:
            self.assertTrue(is_even(4))
            self.assertFalse(is_even(5))


def solution_p5() -> None:
    # Minimal logging via print
    print("Starting task...")
    print("Task complete.")


def solution_p6() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", action="store_true")
    args = parser.parse_args([])
    if args.version:
        print("v1.0")


def solution_p7() -> None:
    def parse_int(s: str) -> int:
        return int(s)

    try:
        parse_int("abc")
    except ValueError:
        print("Caught ValueError")


def solution_p8() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=["add", "sub"])
    args = parser.parse_args(["add"])
    print(args.operation)


def solution_p9() -> None:
    cases = [(2, 3, 5), (5, 5, 10)]
    for a, b, expected in cases:
        assert add(a, b) == expected


def solution_p10() -> None:
    # Testing verifies expected outputs; debugging finds the cause of incorrect behavior.
    print("Testing checks correctness; debugging finds causes of failure.")


def run_demos() -> None:
    # Run tests programmatically
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestCalculator)
    unittest.TextTestRunner(verbosity=1).run(suite)


if __name__ == "__main__":
    # run_demos()  # uncomment to run tests
    run_cli()
