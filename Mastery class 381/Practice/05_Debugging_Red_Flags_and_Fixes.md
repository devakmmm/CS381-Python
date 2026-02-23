# Debugging Red Flags and Fixes

## Fast Debug Table
- Symptom: `TypeError` about positional/keyword mismatch.
- Likely cause: violating `/` and `*` rules.
- Quick test: rewrite call with explicit positional and keyword separation.
- Fix: match signature contract exactly.

- Symptom: output grows across repeated calls unexpectedly.
- Likely cause: mutable default argument.
- Quick test: print `id(default_obj)` between calls.
- Fix: use `None` default and initialize inside function.

- Symptom: list changed in two variables at once.
- Likely cause: aliasing (`b = a`) then mutation.
- Quick test: print `id(a), id(b)`.
- Fix: clone when needed (`a[:]` or `list(a)`).

- Symptom: loop never ends or exits too early with `yield/send`.
- Likely cause: wrong coroutine reset branch.
- Quick test: trace each `yield` value and each `send` input.
- Fix: separate state-advance path from reset path.

- Symptom: decorator seems to ignore original function.
- Likely cause: wrapper returns alternative value without calling `func`.
- Quick test: add print before and after `func(*args, **kwargs)`.
- Fix: call original function unless replacement is intentional.

- Symptom: unexpected `None` value where result expected.
- Likely cause: forgot `return`.
- Quick test: add assert on function result type.
- Fix: return computed value explicitly.

## 5-Minute Recovery Protocol
- Step 1: reduce to smallest failing input.
- Step 2: write expected vs actual output.
- Step 3: trace variable changes line-by-line.
- Step 4: patch one hypothesis only.
- Step 5: rerun normal + edge case.

## Error Log Template
- Question:
- Bug type:
- Wrong assumption:
- Correct rule:
- New guard test:
