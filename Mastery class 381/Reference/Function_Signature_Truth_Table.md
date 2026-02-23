# Function Signature Truth Table

## Pattern 1
```python
def f(a, /, b, *, c):
    ...
```
- Valid: `f(1, 2, c=3)`
- Valid: `f(1, b=2, c=3)`
- Invalid: `f(a=1, b=2, c=3)` because `a` is positional-only.
- Invalid: `f(1, 2, 3)` because `c` is keyword-only.

## Pattern 2
```python
def f(*, a, b):
    ...
```
- Valid: `f(a=1, b=2)`
- Invalid: `f(1, 2)` because both are keyword-only.

## Pattern 3
```python
def f(a, b, /):
    ...
```
- Valid: `f(1, 2)`
- Invalid: `f(a=1, b=2)` because both are positional-only.

## Pattern 4
```python
def f(a, *args, b):
    ...
```
- Valid: `f(1, b=2)`
- Valid: `f(1, 9, 8, b=2)`
- Invalid: `f(1, 2, 3)` because `b` is keyword-only.

## Pattern 5
```python
def f(x, y=10):
    ...
```
- Valid: `f(5)` uses default `y=10`.
- Valid: `f(5, 20)` overrides default.

## Signature Debug Sequence
- Step 1: mark positional-only, normal, keyword-only buckets.
- Step 2: map each argument in call to a bucket.
- Step 3: check duplicate assignments and missing required parameters.
- Step 4: predict success/error before running.
