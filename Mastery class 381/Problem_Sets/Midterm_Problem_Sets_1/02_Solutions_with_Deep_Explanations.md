# Midterm Problem Set 1 - Solutions with Deep Explanations

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/midterm-problem-sets1

## Problem 1: Generate Matrix
<a id="problem-1-generate-matrix"></a>

### 1) Plain-English Restatement
Solve `Generate Matrix` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: List and Dict Comprehensions, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Translate comprehension into explicit loop logic, then verify filter and transform order.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function `generate_matrix(n: int, m: int) -> list[list[int]]` that generates an `n × m` matrix where each element is the sum of its row and column indices.

Return the matrix as a list of lists.

Example:

```
matrix = generate_matrix(3, 3)
print(matrix)
# Expected Output:
# [[0, 1, 2], [1, 2, 3], [2, 3, 4]]
```

#### Original Solution (as provided)
```
def generate_matrix(n: int, m: int) -> list[list[int]]:
    matrix = []
    for i in range(n):
        row = []
        for j in range(m):
            row.append(i + j)
        matrix.append(row)
    return matrix
```

Alternatively, using list comprehension:

```
def generate_matrix(n: int, m: int) -> list[list[int]]:
    return [[i + j for j in range(m)] for i in range(n)]
```

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `matrix = generate_matrix(3, 3)` -> Performs one of the required data/state transformations for this pattern.
- `print(matrix)` -> Displays the runtime output used for verification.
- `# Expected Output:` -> Performs one of the required data/state transformations for this pattern.
- `# [[0, 1, 2], [1, 2, 3], [2, 3, 4]]` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Generate Matrix' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Generate Matrix'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `comprehension`

### Related Topics
- List and Dict Comprehensions (`../../01_Master_Topic_Map.md#list-and-dict-comprehensions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 4: Nested Generator Expression Sum (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-4-nested-generator-expression-sum)
- Final Problem Set 1 Problem 5: Generator Comprehension with Tuples (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-5-generator-comprehension-with-tuples)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 2: Function Composition
<a id="problem-2-function-composition"></a>

### 1) Plain-English Restatement
Solve `Function Composition` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Closures and State, Mutation and References, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Identify captured variables, then trace how each nested function mutates or reads that state.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function `compose(*funcs)` that accepts a variable number of function references and returns a closure. The closure should compose the functions (i.e., apply them in sequence from right to left).

Example usage:

```
def add_one(x):
   return x + 1
 
def triple(x):
   return 3 * x
 
def square(x):
   return x * x
 
composed_fn = compose(square, add_one)
print(composed_fn(3))  # Output: 16
 
result = compose(square, add_one, triple)(3)
print(result)  # Output: 100
```

#### Original Solution (as provided)
```
def compose(*funcs):
    def composed(x):
        result = x
        for func in reversed(funcs):
            result = func(result)
        return result
    return composed
```

Explanation: The returned closure `composed` takes an argument `x` and applies each function in reverse order to it. For `compose(square, add_one)(3)`: first `add_one(3) = 4`, then `square(4) = 16`.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def add_one(x):` -> Defines the function interface and names the callable being tested.
- `return x + 1` -> Returns the computed value directly to the caller.
- `def triple(x):` -> Defines the function interface and names the callable being tested.
- `return 3 * x` -> Returns the computed value directly to the caller.
- `def square(x):` -> Defines the function interface and names the callable being tested.
- `return x * x` -> Returns the computed value directly to the caller.
- `composed_fn = compose(square, add_one)` -> Performs one of the required data/state transformations for this pattern.
- `print(composed_fn(3))  # Output: 16` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Extend the closure with a `peek()` function that reads state without mutation.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Add history size limits and define behavior when undo history is exhausted.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Convert the closure pattern to an equivalent class implementation.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `closure`

### Related Topics
- Closures and State (`../../01_Master_Topic_Map.md#closures-and-state`)
- Mutation and References (`../../01_Master_Topic_Map.md#mutation-and-references`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Midterm Problem Set 1 Problem 3: Counter Closure (../Midterm_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-counter-closure)

## Problem 3: Counter Closure
<a id="problem-3-counter-closure"></a>

### 1) Plain-English Restatement
Solve `Counter Closure` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Closures and State, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Identify captured variables, then trace how each nested function mutates or reads that state.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Create a closure `make_counter` that maintains an internal count state, initialized with the value of `start`. `make_counter` should accept an integer keyword argument `start` (default: `0`)

`make_counter` should return a tuple of three functions:

- `adjust`: Accepts an integer keyword argument `amount` (default: `1`). It will adjust the count state by the given `amount` and return the updated value.
- `reset`: Resets the count state to its initial state and returns the updated value.
- `undo`: Reverts the count state to its previous value before the last operation and returns it. If `undo` is called multiple times beyond the stored history, the count state remains at `start`.

Example:

```
adjust, reset, undo = make_counter(10)
print(adjust(4))  # Output: 14
print(adjust(-8))  # Output: 6
print(adjust())  # Output: 7
print(adjust())  # Output: 8
print(undo()) # Output: 7
print(undo()) # Output: 6
 
print(reset()) # Output: 10
 
# (No more `undo` history after this point. Any further calls to `undo`
# should result in the internal count state simply remaining at its original value)
 
print(undo()) # Output: 10
print(undo()) # Output: 10
```

#### Original Solution (as provided)
```
def make_counter(start=0):
    count = start
    initial = start
    history = []
 
    def adjust(amount=1):
        nonlocal count
        history.append(count)
        count += amount
 
        return count
 
    def reset():
        nonlocal count
        history.clear()
        count = initial
 
        return count
 
    def undo():
        nonlocal count
        if history:
            count = history.pop()
 
        return count
 
    return adjust, reset, undo
```

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `adjust, reset, undo = make_counter(10)` -> Performs one of the required data/state transformations for this pattern.
- `print(adjust(4))  # Output: 14` -> Displays the runtime output used for verification.
- `print(adjust(-8))  # Output: 6` -> Displays the runtime output used for verification.
- `print(adjust())  # Output: 7` -> Displays the runtime output used for verification.
- `print(adjust())  # Output: 8` -> Displays the runtime output used for verification.
- `print(undo()) # Output: 7` -> Displays the runtime output used for verification.
- `print(undo()) # Output: 6` -> Displays the runtime output used for verification.
- `print(reset()) # Output: 10` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Extend the closure with a `peek()` function that reads state without mutation.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Add history size limits and define behavior when undo history is exhausted.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Convert the closure pattern to an equivalent class implementation.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `closure`

### Related Topics
- Closures and State (`../../01_Master_Topic_Map.md#closures-and-state`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Midterm Problem Set 1 Problem 2: Function Composition (../Midterm_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-function-composition)

## Problem 4: List Reference and Deletion
<a id="problem-4-list-reference-and-deletion"></a>

### 1) Plain-English Restatement
Solve `List Reference and Deletion` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Mutation and References, Slicing and Indexing, Object-Oriented Programming
- Difficulty: Easy

### 3) Reliable Strategy
- Track object identity vs variable names; decide whether code mutates an object or rebinds a name.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Consider the following scenario:

```
a = [1, 2, 3]
b = a
del a[1]
```

**(a)** Determine if modifying `a` in the above manner affects `b`. Why or why not?

#### Original Solution (as provided)
Yes, modifying `a` affects `b`. Both `a` and `b` reference the same list object in memory. When you execute `del a[1]`, you’re deleting the element at index 1 from the list object itself. Since `b` points to the same list, `b` will also reflect the change. After `del a[1]`, both `a` and `b` will be `[1, 3]`.

**(b)** What if line 3 instead read `del a`. Would this have an effect on `b`? Why or why not?

Solution

No, deleting the variable `a` itself would not affect `b`. `del a` removes the reference `a`, not the list object. The list object still exists in memory and is referenced by `b`. After `del a`, you cannot access the list through `a`, but `b` still holds a reference to the list and can access it normally.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `a = [1, 2, 3]` -> Performs one of the required data/state transformations for this pattern.
- `b = a` -> Performs one of the required data/state transformations for this pattern.
- `del a[1]` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'List Reference and Deletion' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'List Reference and Deletion'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `mutation-reference`

### Related Topics
- Mutation and References (`../../01_Master_Topic_Map.md#mutation-and-references`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Final Problem Set 1 Problem 8: Dictionary Copy Behavior (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-8-dictionary-copy-behavior)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 5: Remove Every Nth Element
<a id="problem-5-remove-every-nth-element"></a>

### 1) Plain-English Restatement
Solve `Remove Every Nth Element` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Mutation and References, Formatting and Type Conversions, Slicing and Indexing
- Difficulty: Easy

### 3) Reliable Strategy
- Track object identity vs variable names; decide whether code mutates an object or rebinds a name.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Given a list of integers, write a function `remove_every_nth_element(elements: list[int], n: int)` that removes every n-th element from the list without creating a new list. Use the `del` keyword.

Example:

```
mylist = [1, 2, 3, 4, 5, 6]
remove_every_nth_element(mylist, 2)
print(mylist)
# Expected Output: [1, 3, 5]
```

#### Original Solution (as provided)
```
def remove_every_nth_element(elements: list[int], n: int) -> None:
    i = n - 1  # Start at the n-th element (0-indexed)
    while i < len(elements):
        del elements[i]
        i += n - 1  # Move to the next n-th element (The -1 accounts for the deletion)
```

Explanation: We start at index `n-1` (the n-th element in 1-indexed terms). After deleting an element, the next n-th element is at the same index plus `n-1` because one element was removed.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `mylist = [1, 2, 3, 4, 5, 6]` -> Performs one of the required data/state transformations for this pattern.
- `remove_every_nth_element(mylist, 2)` -> Performs one of the required data/state transformations for this pattern.
- `print(mylist)` -> Displays the runtime output used for verification.
- `# Expected Output: [1, 3, 5]` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Remove Every Nth Element' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Remove Every Nth Element'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `mutation-reference`

### Related Topics
- Mutation and References (`../../01_Master_Topic_Map.md#mutation-and-references`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)

### Related Problems
- Final Problem Set 1 Problem 8: Dictionary Copy Behavior (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-8-dictionary-copy-behavior)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 6: Flatten Nested List
<a id="problem-6-flatten-nested-list"></a>

### 1) Plain-English Restatement
Solve `Flatten Nested List` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a recursive function `flatten(mylist: list) -> list` that takes a deeply nested list (e.g., `[[1, [2, 3]], 4, [5, [6, 7]]]`) and returns a flattened list.

Example:

```
nested_list = [[1, [2, 3]], 4, [5, [6, 7]]]
flat_list = flatten(nested_list)
print(flat_list)
# Expected Output: [1, 2, 3, 4, 5, 6, 7]
```

#### Original Solution (as provided)
```
def flatten(mylist: list) -> list:
    result = []
    for item in mylist:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
```

Explanation: For each item in the list, check if it’s a list. If it is, recursively flatten it and extend the result. Otherwise, append the item directly.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `nested_list = [[1, [2, 3]], 4, [5, [6, 7]]]` -> Performs one of the required data/state transformations for this pattern.
- `flat_list = flatten(nested_list)` -> Performs one of the required data/state transformations for this pattern.
- `print(flat_list)` -> Displays the runtime output used for verification.
- `# Expected Output: [1, 2, 3, 4, 5, 6, 7]` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Flatten Nested List' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Flatten Nested List'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 7: Palindrome Check
<a id="problem-7-palindrome-check"></a>

### 1) Plain-English Restatement
Solve `Palindrome Check` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function `is_palindrome(s: str) -> bool` that checks whether a given string is a palindrome. The function should ignore case differences.

Example:

```
print(is_palindrome("Madam"))  # Output: True
print(is_palindrome("Hello"))  # Output: False
```

#### Original Solution (as provided)
```
def is_palindrome(s: str) -> bool:
    s = s.lower()
    return s == s[::-1]
```

Explanation: Convert the string to lowercase and compare it with its reverse. If they’re equal, it’s a palindrome.

**Alternatively:**

```
def is_palindrome(s: str) -> bool:
    s = s.lower()
    left = 0
    right = len(s) - 1
 
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
```

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(is_palindrome("Madam"))  # Output: True` -> Displays the runtime output used for verification.
- `print(is_palindrome("Hello"))  # Output: False` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Palindrome Check' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Palindrome Check'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 8: Prime Factors
<a id="problem-8-prime-factors"></a>

### 1) Plain-English Restatement
Solve `Prime Factors` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function `prime_factors(n: int) -> list[int]` that returns all prime factors of a given integer `n`.

Example:

```
print(prime_factors(28))  # Output: [2, 2, 7]
```

#### Original Solution (as provided)
```
def prime_factors(n: int) -> list[int]:
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors
```

Explanation: Start with divisor 2 and repeatedly divide n by the smallest divisor. When no more small divisors work, if n > 1, it itself is a prime factor.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(prime_factors(28))  # Output: [2, 2, 7]` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Prime Factors' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Prime Factors'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 9: Transpose Matrix
<a id="problem-9-transpose-matrix"></a>

### 1) Plain-English Restatement
Solve `Transpose Matrix` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: List and Dict Comprehensions, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Translate comprehension into explicit loop logic, then verify filter and transform order.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function `transpose(matrix: list[list[int]]) -> list[list[int]]` that takes a square matrix and returns its transpose.

Example:

```
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
transposed = transpose(matrix)
print(transposed)
# Expected Output:
# [[1, 4, 7],
#  [2, 5, 8],
#  [3, 6, 9]]
```

#### Original Solution (as provided)
```
def transpose(matrix: list[list[int]]) -> list[list[int]]:
    n = len(matrix)
    transposed = [[0] * n for _ in range(n)]
 
    for i in range(n):
        for j in range(n):
            transposed[j][i] = matrix[i][j]
 
    return transposed
```

Alternatively, using list comprehension:

```
def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]
```

If you’ve learned about the `zip` global builtin, you can also do:

```
def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*matrix)]
```

**Explanation:** Create a new matrix where the rows and columns are swapped. Since zip returns an iterator of tuples, we convert each tuple back to a list.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` -> Performs one of the required data/state transformations for this pattern.
- `transposed = transpose(matrix)` -> Performs one of the required data/state transformations for this pattern.
- `print(transposed)` -> Displays the runtime output used for verification.
- `# Expected Output:` -> Performs one of the required data/state transformations for this pattern.
- `# [[1, 4, 7],` -> Performs one of the required data/state transformations for this pattern.
- `#  [2, 5, 8],` -> Performs one of the required data/state transformations for this pattern.
- `#  [3, 6, 9]]` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Transpose Matrix' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Transpose Matrix'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `comprehension`

### Related Topics
- List and Dict Comprehensions (`../../01_Master_Topic_Map.md#list-and-dict-comprehensions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 4: Nested Generator Expression Sum (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-4-nested-generator-expression-sum)
- Final Problem Set 1 Problem 5: Generator Comprehension with Tuples (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-5-generator-comprehension-with-tuples)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 10: Merge Sorted Lists
<a id="problem-10-merge-sorted-lists"></a>

### 1) Plain-English Restatement
Solve `Merge Sorted Lists` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Sorting and Key Functions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function `merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]` that merges two sorted lists into a single sorted list without using the built-in `sorted()` function.

Example:

```
result = merge_sorted_lists([1, 3, 5], [2, 4, 6])
print(result)
# Expected Output: [1, 2, 3, 4, 5, 6]
```

#### Original Solution (as provided)
```
def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
    result = []
    i, j = 0, 0
 
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
 
   # at this point either i or j is at the end of its list, so we can just blindly add the rest for both lists
    result.extend(list1[i:])
    result.extend(list2[j:])
 
    return result
```

Explanation: Use two pointers to traverse both lists, comparing elements and appending the smaller one. After one list is exhausted, append the remaining elements from the other list.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `result = merge_sorted_lists([1, 3, 5], [2, 4, 6])` -> Performs one of the required data/state transformations for this pattern.
- `print(result)` -> Displays the runtime output used for verification.
- `# Expected Output: [1, 2, 3, 4, 5, 6]` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Merge Sorted Lists' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Merge Sorted Lists'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Sorting and Key Functions (`../../01_Master_Topic_Map.md#sorting-and-key-functions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 11: Rotate List
<a id="problem-11-rotate-list"></a>

### 1) Plain-English Restatement
Solve `Rotate List` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Slicing and Indexing, Object-Oriented Programming
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function `rotate_list(items: list, k: int) -> None` that rotates the list `k` positions to the right in-place, modifying the original list. Do not use the `insert` method of a list.

Example:

```
elements = [1, 2, 3, 4, 5]
rotate_list(elements, 2)
print(elements) # Expected Output: [4, 5, 1, 2, 3]
```

#### Original Solution (as provided)
```
def rotate_list(items: list, k: int) -> None:
   n = len(items)
 
   for _ in range(k):
      for i in range(n - 1, 0, -1):
         items[i], items[i - 1] = items[i - 1], items[i]
```

```
# This approach isn't truly in-place since it creates a new list slice,
# but it accomplishes the task of mutating the original list.
def rotate_list(items: list, k: int) -> None:
    n = len(items)
    k = k % n  # Handle cases where k > n
    items[:] = items[-k:] + items[:-k]
```

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `elements = [1, 2, 3, 4, 5]` -> Performs one of the required data/state transformations for this pattern.
- `rotate_list(elements, 2)` -> Performs one of the required data/state transformations for this pattern.
- `print(elements) # Expected Output: [4, 5, 1, 2, 3]` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Rotate List' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Rotate List'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)
