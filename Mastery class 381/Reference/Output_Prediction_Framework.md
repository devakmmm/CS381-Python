# Output Prediction Framework

## The 6-Step Method
- Step 1: Copy code and number each executable line.
- Step 2: Create a trace table with columns:
- `line`
- `state change`
- `output`
- Step 3: Resolve function signatures and defaults before tracing calls.
- Step 4: Track mutation separately from reassignment.
- Step 5: For generators/decorators, separate function-call time from iteration time.
- Step 6: Verify final answer by replaying only output-producing lines.

## Mini Trace Template
```text
line | state change                  | output
-----+-------------------------------+--------
1    | a = [1,2,3]                   |
2    | b references same list as a   |
3    | delete index 1 from list      |
4    |                               | [1,3]
```

## High-Risk Patterns
- Mutable default args.
- Alias + in-place mutation.
- Keyword-only/positional-only mismatch.
- Decorator wrapper replacing function behavior.
- Walrus operator used in expression context.

## Sanity Checks Before Finalizing
- Did I distinguish printed text from returned values?
- Did I account for every side-effecting line?
- Did I test at least one edge case mentally?
