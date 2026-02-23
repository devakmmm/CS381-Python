# Patterns and Code Templates

## Closure Template
```python
def make_stateful(start=0):
    state = start
    def update(delta=1):
        nonlocal state
        state += delta
        return state
    return update
```

## Decorator Template
```python
from functools import wraps

def log_calls(func):
    count = 0
    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        return func(*args, **kwargs)
    return wrapper
```

## Generator Reset Template
```python
def resettable_counter():
    i = 0
    while True:
        signal = yield i
        if signal is not None:
            i = 0
        else:
            i += 1
```
