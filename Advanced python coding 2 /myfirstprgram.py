"""
Notes on *args and **kwargs in Python:

*args  -> variatic function. * means any number of argumennts. collects extra positional arguments into a tuple.
**kwargs -> collects extra keyword arguments into a dict.

The names "args" and "kwargs" are just conventions; the * and ** are what matter.
*kwargs (single *) is NOT the same as **kwargs; it would just capture positional
args into a tuple named "kwargs", which is confusing and uncommon.
"""

def f(a, b, *args, **kwargs):
    print(a, b)        # required positional
    print(args)        # extra positional as tuple
    print(kwargs)      # extra keywords as dict

f(1, 2, 3, 4, x=10, y=20)
# Output:
# 1 2                  -> a=1, b=2 (required positional)
# (3, 4)               -> extra positional collected into args
# {'x': 10, 'y': 20}   -> extra keywords collected into kwargs

# Unpacking examples:
nums = (1, 2, 3)
opts = {"x": 10}
f(*nums, **opts)
# Output:
# 1 2                  -> a=1, b=2
# (3,)                 -> args gets the remaining positional value
# {'x': 10}            -> kwargs gets keyword args from opts

# Keyword-only args (requires * in the signature):
def g(a, *, debug=False):
    print(a, debug)

g(1, debug=True)
# Output:
# 1 True               -> debug must be passed as a keyword

# Positional-only args (Python 3.8+ uses /):
def h(x, /, y):
    print(x, y)

h(1, y=2)
# Output:
# 1 2                  -> x is positional-only, y can be keyword

"""
Print examples (like the IDLE shell screenshot).
In the interactive shell, typing 1+1 shows 2.
In a script, you must use print(1+1) to see the result.
"""

# print(1+1)
# Output:
# 2

print(1)
# Output:
# 1

print(1, 2, 3)
# Output:
# 1 2 3

print(1, 2, 3, "hi")
# Output:
# 1 2 3 hi

print(1, 2, 3, "hi", sep="*")
# Output:
# 1*2*3*hi            -> sep controls what goes between items

print(1, 2, 3, "hi", sep="")
# Output:
# 123hi               -> no separator

print(1, 2, 3, "hi", sep="", end="")
# Output:
# 123hi               -> end controls what is printed after (no newline here)

print("please enter y/n", end=" ")
# Output:
# please enter y/n     -> trailing space, still no newline
