# Final Problem Set 1 - Patterns and Templates

## Patterns Seen
- `closure`
- `comprehension`
- `decorator`
- `function-signature`
- `generators-coroutines`
- `higher-order-functions`
- `mutation-reference`
- `oop`
- `sorting-key`
- `type-conversion`

## Reusable Templates

```python
# Signature-check template
def check_signature_calls():
    # 1) classify positional-only, positional-or-keyword, keyword-only
    # 2) test a valid call
    # 3) test one invalid call and explain why
    pass
```

```python
# Generator state template
def make_gen():
    state = 0
    while True:
        incoming = yield state
        if incoming is not None:
            state = incoming
        else:
            state += 1
```
