# Midterm Problem Set 3 - Problems

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/midterm-problem-sets3

## Problem 1: Assignment Expression Syntax

Is there a difference between these two lines of code? Would they result in an runtime error?

```
x = (a = 5)
```

```
x = a = 5
```

## Problem 2: Walrus Operator and Assignment

What is the final value of `a`?

```
print(a := 10)
a = 20
print(a := a + 5)
```

## Problem 3: Walrus Operator in Print statement

What is the output of this code? Explain the difference between the two approaches. Any errors?

```
# Approach 1
print(a = 7)
 
# Approach 2
print(a := 7)
```

## Problem 4: While Loop with Assignment

Identify and fix the error in this code. Can you fix this by adding just one more character?

```
while input_str = input("Enter text: "):
    print(input_str)
```

## Problem 5: Floor Division vs Int Conversion

Explain the difference between the `//` operator and `int` for division truncation.

```
>>> 2.9 // 1
>>> int(2.9 / 1)
>>> -2.9 // 1
>>> int(-2.9 / 1)
```

## Problem 6: Boolean Type Conversions

Explain the output of these expressions:

```
print(bool('False'))
print(bool(''))
print(bool(0.0))
print(bool([]))
```

## Problem 7: String Format with Positional Arguments

What will the output be?

```
print("{} {} {}".format("seven", "eight", "nine"))
```

## Problem 8: String Format with Repeated Indices

What will the output be?

```
print("{0} is the first, {1} is the second, and {0} is the first again".format("one", "two"))
```

## Problem 9: String Format Mixed Arguments

What will the output be?

```
print("{0}, {val1}, and {1}.".format("the penguin borrowed a ladder", "the kangaroo came by for a smoke", val1="the otter mugged me"))
```

## Problem 10: String Format Named Arguments

What will the output be?

```
print("{1} {0} {val1}".format("the penguin borrowed a ladder", "the kangaroo came by for a smoke", val1="the otter mugged me"))
```
