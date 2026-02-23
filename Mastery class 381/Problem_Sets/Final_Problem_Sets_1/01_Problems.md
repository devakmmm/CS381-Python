# Final Problem Set 1 - Problems

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/final-problem-sets1

## Problem 1: Function Logger Decorator with Generators

Given the following Python code:

```
from functools import wraps
 
def function_logger(func):
    counter = 0
 
    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal counter
 
        counter += 1
        result = func(*args, **kwargs)
 
        print(f"The function {func.__name__} has run {counter} times")
 
        return result
    return wrapper
 
 
@function_logger
def count_generator():
    i = 0
    while True:
        yield i
        i += 1
 
 
@function_logger
def do_nothing() -> None:
    pass
 
 
gen = count_generator()
for _ in range(5):
    print(next(gen))
 
for _ in range(5):
    do_nothing()
```

**(a)** How many times will the output `The function count_generator has run n times` be printed?

## Problem 2: Fibonacci Coroutine with Send

Write a coroutine function that yields Fibonacci numbers indefinitely, but allows resetting its state via `send()`. The coroutine will receive any integer value as a sentinel for resetting its state.

Example usage:

```
fib_gen = fibonacci_generator()
 
# Generate some numbers
print(next(fib_gen))  # 0
print(next(fib_gen))  # 1
print(next(fib_gen))  # 1
print(next(fib_gen))  # 2
print(next(fib_gen))  # 3
 
# Reset the sequence
print(fib_gen.send(0))  # 0
 
# Start over
print(next(fib_gen))  # 1
print(next(fib_gen))  # 1
```

## Problem 3: Decorator Replacing Generator

What will be the output of the following code?

```
def decorator(func):
    def inner():
        return (x for x in range(5))
 
    return inner
 
@decorator
def gen():
    for x in range(3):
        yield x
 
print(sum(gen()))
```

## Problem 4: Nested Generator Expression Sum

Determine the output of this nested generator comprehension:

```
print(sum(x for x in (y for y in range(3))))
```

## Problem 5: Generator Comprehension with Tuples

Is there a syntax error in this code? If not, determine the output:

```
gen = ((x * y,) for x in range(2) for y in range(2))
print(list(gen))
```

## Problem 6: Multiple Decorators Order

Predict the output of the following code involving multiple decorators:

```
def dec1(func):
    def wrapper(x):
        return func(x) * 10
    return wrapper
 
 
def dec2(func):
    def wrapper(x):
        return -func(x)
    return wrapper
 
 
def dec3(func):
    def wrapper(x):
        return func(x) + 5
    return wrapper
 
 
@dec1
@dec2
@dec3
def number(n):
    return n
 
 
print(number(5))
```

## Problem 7: Nested Generator Expression Trace

Trace the following nested generator expression. What is the output of the print statements?

```
gen = ((x, y, z) for x in 'abc' for y in '123' for z in [True, False])
 
print(next(gen))
print(next(gen))
print(next(gen))
```

## Problem 8: Dictionary Copy Behavior

What is the output of the following code? If we want the output to be the opposite, what do we have to change about the code?

```
data = {
    "name": "General Kenobi",
    "lines": {
        "hello there": 1,
        "this is where the fun begins": 0,
    }
}
 
new_data = data.copy()
new_data["lines"]["hello there"] = 2
 
print(data == new_data)
```

## Problem 9: Dictionary Unpacking

What is the output?

```
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}
 
d2 = {**d1, **d2}
print(d2)
```

## Problem 10: Memoization Function

Write a function `create_memo` to memoize another function `func`. The signature of `func` is expected to be a function that takes a single integer argument and returns an integer.

The `create_memo` function should:

- Accept a function reference `func` as an argument.
- Return a new function that caches the results of `func` for each unique input. It will also have the same signature as `func`.

Example Usage:

```
def square(x):
    print(f"Computing {x} squared... ", end="")
    return x * x
 
def factorial(x):
    print(f"Computing {x} factorial... ", end="")
    fact = 1
    for i in range(2, x + 1):
        fact *= i
 
    return fact
 
memoized_square = create_memo(square)
print(memoized_square(5))  # Output: Computing 5 squared... 25
print(memoized_square(5))  # Output: 25 (cached)
print(memoized_square(7))  # Output: Computing 7 squared... 49
print(memoized_square(5))  # Output: 25 (cached)
print(memoized_square(7))  # Output: 49 (cached)
 
memoized_factorial = create_memo(factorial)
print(memoized_factorial(3)) # Output: Computing 3 factorial... 6
print(memoized_factorial(3)) # Output: 6 (cached)
print(memoized_factorial(3)) # Output: 6 (cached)
```

## Problem 11: Duplicate Header Detection

**Background**

Consider a dataset represented as a table with headers and rows. A well-formed dataset should have a single header row followed by data rows.

**Example Table**

| Term | Subject | Course Number | Instructor |
| --- | --- | --- | --- |
| Spring 2025 | CSCI | 381 | Waxman, Jerry |
| Spring 2025 | CSCI | 320 | Boklan, Kent |
| Spring 2025 | MATH | 245 | Gangaram, Elliot |

However, sometimes datasets may be malformed and contain duplicate header rows within the data rows, which can lead to confusion during data processing.

| Term | Subject | Course Number | Instructor |
| --- | --- | --- | --- |
| Term | Subject | Course Number | Instructor |
| Spring 2025 | CSCI | 381 | Waxman, Jerry |
| Spring 2025 | CSCI | 320 | Boklan, Kent |
| Spring 2025 | MATH | 245 | Gangaram, Elliot |

Consider the following manner in which we can represent the values in the headers and rows as arrays:

Representation of Headers (labels): `["Term", "Subject", "Course Number", "Instructor"]`

Representation of a Row: `["Spring 2025", "CSCI", "381", "Waxman, Jerry"]`

The i-th value in the row corresponds to the i-th label.

**(a)**: Implement a function `is_heuristic_match`.

This function decides whether the first row is a duplicate header row based on a heuristic. If enough positions match, the first row is considered a duplicate header row. Depending on the value of `threshold`, the function returns `True` if the ratio of matching positions to total positions is greater than or equal to `threshold`.

```
def is_heuristic_match(data, *, threshold) -> bool:
    pass
```

Where `data` is a dictionary with keys:

- `headers`: a list of strings representing the expected column labels.
- `rows`: a list of lists, where each inner list represents a row of data.
- `threshold`: a float in the range `[0, 1]` representing the minimum ratio of matching positions required to consider the first row a duplicate header row.

Assume that `n` is less than or equal to the number of rows in `data["rows"]`.

Example usage:

```
data = {
    "headers": ["Term", "Subject", "Course Number", "Instructor"],
    "rows": [
        ["Term", "Subject", "Course Number", "Professor"],
        ["Spring 2025", "CSCI", "381", "Waxman, Jerry"],
    ]
}
 
print(is_heuristic_match(data, threshold=0.75))
# Expected Output: True
# Explanation: Since 3 out of 4 positions match (a 0.75 ratio), then this is considered a duplicate header row since it meets the threshold of 0.75.
 
print(is_heuristic_match(data, threshold=0.80))
# Expected Output: False
# Explanation: Since 3 out of 4 positions match (a 0.75 ratio), then this is NOT considered a duplicate header row
```

## Problem 12: File Processing with Line Filtering

In this problem, you will write functions to process text files.

Assume you have access to a global variable `PUNCTUATION` that is a string containing all possible punctuation characters. If you are asked to analyze individual words, make sure to normalize the words by stripping the punctuation from the ends of words. ie. a word like `"hello!"` should be treated as `"hello"`.

Hint

**defaultdict** from the `collections` module can be useful for counting occurrences of words without needing to check if the key exists first. It can help to reduce boilerplate code when counting.

The below code creates a `defaultdict` where the values for missing keys default to 0, but is unnecessarily verbose compared to using `defaultdict(int)`

```
from collections import defaultdict
 
word_count = defaultdict(lambda: 0)
```

`defaultdict(int)` works as an equivalent to `defaultdict(lambda: 0)` because invoking `int()` returns 0, therefore `int` can act as a callback that returns 0 for initializing values for missing keys.

```
from collections import defaultdict
 
word_count = defaultdict(int)
```

**(a)** Write a function that opens the file, reads all lines, and prints only the lines that contain more than 30 characters.

## Problem 13: Unique Words and Text Processing

In this problem, you will write functions to process text files.

Assume you have access to a global variable `PUNCTUATION` that is a string containing all possible punctuation characters. If you are asked to analyze individual words, make sure to normalize the words by stripping the punctuation from the ends of words. ie. a word like `"hello!"` should be treated as `"hello"`.

**(a)** Write a function that takes a filename and returns the number of unique words in the file (case-insensitive).
