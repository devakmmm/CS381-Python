# Final Problem Set 2 - Problems

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/final-problem-sets2

## Problem 1: Transform Strings Lambda

Write a lambda function `transform_strings` that accepts a list of strings and returns a new list where each string is reversed if its length is even, otherwise it should be converted to uppercase.

Example Usage:

```
transform_strings = # define your lambda here
print(transform_strings(["hello", "world", "python", "is", "fun"]))
# Expected Output: ['HELLO', 'WORLD', 'nohtyp', 'si', 'FUN']
```

## Problem 2: Filter and Transform Lambda

Write a lambda function `filter_and_transform` that accepts a list of integers, an integer `threshold`, and returns a new list where:

- All odd numbers are squared.
- All even numbers are doubled.
- The returned list should not contain numbers less than the given `threshold`.

```
print(filter_and_transform([5, 12, 8, 15, 3, 20], 10))
# Expected Output: [25, 24, 16, 225, 40]
```

## Problem 3: Count Vowels Lambda

Write a lambda function `count_vowels` that accepts a string and returns the count of vowels (a, e, i, o, u) in the string.

```
print(count_vowels("Hello, World!"))
# Expected Output: 3
```

## Problem 4: Filter Dictionary Lambda

Write a lambda function `filter_dict` that accepts a dictionary and returns a new dictionary containing only key-value pairs where the key’s paired value is greater than a given threshold.

Example Usage:

```
print(filter_dict({'apple': 10, 'dog': 2, 'banana': 7}, 4))
# Expected Output: {'apple': 10, 'banana': 7}
```

## Problem 5: Alternate Case Lambda

Write a lambda function `alternate_case` that accepts a string and returns a new string where characters at even indices are uppercase and odd indices are lowercase.

Example Usage:

```
print(alternate_case("python"))
# Expected Output: "PyThOn"
```

## Problem 6: Group by Parity Lambda

Write a lambda function `group_by_parity` that accepts a list of integers and returns a tuple of two lists: the first containing all even numbers, the second containing all odd numbers, both sorted in ascending order.

Example Usage:

```
print(group_by_parity([3, 1, 4, 1, 5, 9, 2, 6]))
# Expected Output: ([2, 4, 6], [1, 1, 3, 5, 9])
```
