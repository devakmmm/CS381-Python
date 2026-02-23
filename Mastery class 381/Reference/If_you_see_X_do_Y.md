# If You See X, Do Y

- If you see `/` or `*` in a function signature, classify parameter kinds before evaluating calls.
- If you see mutable defaults (`[]`, `{}`), replace with `None` + internal initialization.
- If you see `yield`, trace state across calls instead of treating it like a normal return.
- If you see decorators, expand to wrapper flow and identify where original function is called.
- If you see aliasing (`b = a`), check whether later code mutates object or rebinds name.
- If you see a lambda requirement, first write full `def`, then compress safely.
- If you see format/convert pitfalls, test with negative values and empty values.
