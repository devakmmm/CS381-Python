# Daily Active Recall Cards

## How To Use
- Spend 15-20 minutes daily.
- Hide answers first, answer from memory, then verify.
- Mark each card as `Green`, `Yellow`, or `Red`.

## Card Set
- Q1: What does `/` mean in a function signature?
- A1: Parameters before `/` are positional-only.

- Q2: What does `*` mean in a function signature?
- A2: Parameters after `*` are keyword-only.

- Q3: Why is `def f(x, arr=[]):` risky?
- A3: Same list object is reused across calls.

- Q4: Difference between `sorted(x)` and `x.sort()`?
- A4: `sorted` returns new list, `sort` mutates in place and returns `None`.

- Q5: Difference between mutation and reassignment?
- A5: Mutation changes object contents; reassignment changes variable binding.

- Q6: What does `nonlocal` do?
- A6: Allows nested function to rebind variable from enclosing scope.

- Q7: Why does decorated generator logger print once on creation but not on every `next()`?
- A7: Wrapper runs when generator function is called, not at each iterator advance.

- Q8: `print(a=7)` vs `print(a := 7)`?
- A8: First is syntax error; second is valid assignment expression.

- Q9: `-2.9 // 1` vs `int(-2.9/1)`?
- A9: `//` floors to `-3.0`; `int` truncates to `-2`.

- Q10: What is the simplest way to verify a tricky output question?
- A10: Build a line-by-line state table with variable changes and printed values.

- Q11: One-element tuple syntax?
- A11: `(x,)` with trailing comma.

- Q12: Why can `bool('False')` be `True`?
- A12: Any non-empty string is truthy.

- Q13: What is the key closure pattern?
- A13: Outer state variable + inner function(s) that capture and update it.

- Q14: What is the key generator pattern?
- A14: Preserve state across `yield` boundaries.

- Q15: Exam fail-safe when stuck?
- A15: timebox, solve easier parts first, return later.
