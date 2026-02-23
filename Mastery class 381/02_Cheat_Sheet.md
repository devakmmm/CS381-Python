# Python Exam Cheat Sheet

## Function Signatures
- Positional-only: parameters before `/`
- Keyword-only: parameters after `*`
- Mutable defaults: use `None`, then initialize inside function

## Core Patterns
- Comprehension pattern: `[transform(x) for x in data if predicate(x)]`
- Closure state pattern: outer variable + `nonlocal`
- Decorator pattern: wrapper `(*args, **kwargs)` + `functools.wraps`
- Generator pattern: `yield` values and preserve execution state

## Common Syntax Tests
- `x = (a = 5)` is invalid; `x = (a := 5)` is valid
- `print(a=7)` invalid; `print(a := 7)` valid

## Data Behavior
- `list.sort()` mutates in place and returns `None`
- `sorted(list_obj)` returns a new list
- `//` floors toward negative infinity; `int()` truncates toward zero
