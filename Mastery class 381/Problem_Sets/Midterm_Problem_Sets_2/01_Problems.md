# Midterm Problem Set 2 - Problems

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/midterm-problem-sets2

## Problem 1: Args and Kwargs Output

Given the following code, what will be the output?

```
def func(*args, **kwargs):
    print(args)
    print(kwargs)
 
func(1, 2, 3, a=4, b=5)
```

## Problem 2: Parameter Passing

Analyze the following code and explain the output:

```
def func(a, *args, b):
    print(a, args, b)
 
func(1, 2, 3, 4)
```

## Problem 3: Parameter Passing

Determine whether the following function definition is valid. If not, explain why:

```
def func(a, b, /, c, *, d):
    return a + b + c + d
```

## Problem 4: Parameter Passing

Is there an error in any of the calls to `func`? Why? If not, what is the output for each call to `func`?

```
def func(a, /, b, *, c):
    return a + b + c
 
func(1, 2, 3)
func(a=1, b=3, c=3)
func(1, b=2, c=3)
func(1, 2, c=3)
```

## Problem 5: Parameter Passing

Analyze the following code and explain the behavior:

```
def func(a, b, /):
    return a + b
 
print(func(1, 2))
print(func(a=1, b=2))
```

## Problem 6: Parameter Passing

Determine if the following function works as expected. Explain:

```
def func(*, a, b):
    return a * b
 
print(func(a=3, b=4))
print(func(3, 4))
```

## Problem 7: Default Parameter Values

What is the output of the following code? Explain:

```
def func(x, y=10):
    return x * y
 
print(func(5))
print(func(5, 20))
```

## Problem 8: Parameter Order

Does the following function definition contain any errors? If so, describe them:

```
def func(a=1, b):
    return a + b
```

## Problem 9: Mutable Default Argument Pitfall

Explain the behavior of the following code. Is there any potential pitfall associated with having a keyword argument being assigned a mutable value as a default?

```
def func(a, mylist=[]):
    mylist.append(a)
    return mylist
 
print(func(1))
print(func(2))
```
