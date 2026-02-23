# Common Mistakes and Traps

- Passing positional-only args as keywords.
- Forgetting that keyword-only args require explicit naming.
- Assuming mutable default args reset each call.
- Confusing reassignment (`a = ...`) with mutation (`a.append(...)`).
- Misusing `=` where `:=` is required in expression context.
- Assuming decorated generators run per `next()` call instead of per generator creation call.
- Forgetting tuple trailing comma for one-element tuples: `(x,)`.
- Off-by-one range errors in slicing and index loops.
