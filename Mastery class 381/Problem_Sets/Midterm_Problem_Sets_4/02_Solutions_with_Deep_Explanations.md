# Midterm Problem Set 4 - Solutions with Deep Explanations

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/midterm-problem-sets4

## Problem 1: Sort Tuples by Second Element
<a id="problem-1-sort-tuples-by-second-element"></a>

### 1) Plain-English Restatement
Solve `Sort Tuples by Second Element` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Mutation and References, Lambdas and Higher-Order Functions, Formatting and Type Conversions, Sorting and Key Functions, Object-Oriented Programming
- Difficulty: Medium

### 3) Reliable Strategy
- Track object identity vs variable names; decide whether code mutates an object or rebinds a name.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function that sorts a list of tuples by their second element in ascending order.

```
def sort_by_second(data: list[tuple]) -> list[tuple]:
    # Your code here
```

Example usage:

```
data = [("a", 3), ("b", 1), ("c", 2)]
print(sort_by_second(data))  # Output: [("b", 1), ("c", 2), ("a", 3)]
```

#### Original Solution (as provided)
```
def sort_by_second(data: list[tuple]) -> list[tuple]:
    return sorted(data, key=lambda x: x[1])
```

Alternatively, using `list.sort()`:

```
def sort_by_second(data: list[tuple]) -> list[tuple]:
    data.sort(key=lambda x: x[1])
    return data
```

Explanation: Both the `sorted()` function and the `.sort()` method sort the tuples using a lambda function as the key. The key `lambda x: x[1]` extracts the second element of each tuple for comparison. `sorted()` returns a new sorted list, while `.sort()` sorts the list in place.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def sort_by_second(data: list[tuple]) -> list[tuple]:` -> Defines the function interface and names the callable being tested.
- `# Your code here` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Sort Tuples by Second Element' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Sort Tuples by Second Element'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `mutation-reference`

### Related Topics
- Mutation and References (`../../01_Master_Topic_Map.md#mutation-and-references`)
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Sorting and Key Functions (`../../01_Master_Topic_Map.md#sorting-and-key-functions`)
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Final Problem Set 1 Problem 8: Dictionary Copy Behavior (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-8-dictionary-copy-behavior)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 2: List Comprehension for Divisible Numbers
<a id="problem-2-list-comprehension-for-divisible-numbers"></a>

### 1) Plain-English Restatement
Solve `List Comprehension for Divisible Numbers` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: List and Dict Comprehensions, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Translate comprehension into explicit loop logic, then verify filter and transform order.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Create a list comprehension to generate all numbers divisible by 3 in a given range, eg. 1 to 100 inclusive.

```
def generate_divisible_by_3(lowerbound: int, upperbound: int) -> list[int]:
    # Your return statement here
```

Example usage:

```
print(generate_divisible_by_3(1, 12))  # Output: [3, 6, 9, 12]
```

#### Original Solution (as provided)
```
def generate_divisible_by_3(lowerbound: int, upperbound: int) -> list[int]:
    return [x for x in range(lowerbound, upperbound + 1) if x % 3 == 0]
```

Explanation: The list comprehension iterates through the range from `lowerbound` to `upperbound` (inclusive) and includes only numbers where `x % 3 == 0` (divisible by 3).

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def generate_divisible_by_3(lowerbound: int, upperbound: int) -> list[int]:` -> Defines the function interface and names the callable being tested.
- `# Your return statement here` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'List Comprehension for Divisible Numbers' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'List Comprehension for Divisible Numbers'.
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

## Problem 3: Reverse List Slice
<a id="problem-3-reverse-list-slice"></a>

### 1) Plain-English Restatement
Solve `Reverse List Slice` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Slicing and Indexing
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a function that extracts and reverses a slice of a list (start to end indices inclusive). It should handle out-of-bound cases gracefully. You are not allowed to use the built-in slice operations.

```
def reverse_slice(lst: list[int], start: int, end: int) -> list[int]:
    # Your code here
```

Example usage:

```
lst = [10, 20, 30, 40, 50]
print(reverse_slice(lst, 1, 3))  # Output: [40, 30, 20]
print(reverse_slice(lst, 2, 8))  # Output: [50, 40, 30]
```

#### Original Solution (as provided)
```
def reverse_slice(lst: list[int], start: int, end: int) -> list[int]:
    # Clamp indices to valid range
    start = max(0, min(start, len(lst) - 1))
    end = max(0, min(end, len(lst) - 1))
 
    # Extract and reverse
    result = []
    for i in range(end, start - 1, -1):
        result.append(lst[i])
    return result
```

Explanation: The function first clamps the start and end indices to valid ranges (0 to len(lst)-1). Then it iterates from the end index down to the start index and appends each element to the result list, effectively reversing the slice.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def reverse_slice(lst: list[int], start: int, end: int) -> list[int]:` -> Defines the function interface and names the callable being tested.
- `# Your code here` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Reverse List Slice' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Reverse List Slice'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 4: Apply Transformation Callback
<a id="problem-4-apply-transformation-callback"></a>

### 1) Plain-English Restatement
Solve `Apply Transformation Callback` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Mutation and References, List and Dict Comprehensions, Lambdas and Higher-Order Functions, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a Python function `apply_transformation` that accepts a list of integers and a callback function. `apply_transformation` should return a new list where each element is transformed according to the callback function. The callback function itself should be one that accepts an integer value and returns the transformed value.

Your function should have the following signature:

```
def apply_transformation(numbers, transform_function):
    # Your code here
```

Example usage:

```
my_list = [1, 2, 3]
number_doubler_lambda = ... # create your lambda here
number_squarer_lambda = ... # create your lambda here
 
doubled_nums = apply_transformation(my_list, number_doubler_lambda)
squared_nums = apply_transformation(my_list, number_squarer_lambda)
 
print(doubled_nums) # outputs: [2, 4, 6]
print(squared_nums) # outputs: [1, 4, 9]
```

#### Original Solution (as provided)
**Solution:**

```
def apply_transformation(numbers, transform_function):
    return [transform_function(x) for x in numbers]
```

Example usage:

```
my_list = [1, 2, 3]
number_doubler_lambda = lambda x: x * 2
number_squarer_lambda = lambda x: x ** 2
 
doubled_nums = apply_transformation(my_list, number_doubler_lambda)
squared_nums = apply_transformation(my_list, number_squarer_lambda)
 
print(doubled_nums)  # [2, 4, 6]
print(squared_nums)  # [1, 4, 9]
```

Explanation: The function uses a list comprehension to apply the callback function to each element in the numbers list.

---

The following would be equivalent to the above:

```
def number_doubler(x):
    return x * 2
 
def number_squarer(x):
    return x ** 2
 
my_list = [1, 2, 3]
 
doubled_nums = apply_transformation(my_list, number_doubler_lambda)
squared_nums = apply_transformation(my_list, number_squarer_lambda)
 
print(doubled_nums)  # [2, 4, 6]
print(squared_nums)  # [1, 4, 9]
```

**Bonus:** Would these function definitions meet the same purpose?

```
def number_doubler(x):
    return lambda x: x * 2
 
def number_squarer(x):
    return lambda x: x ** 2
```

**Answer to bonus:** No, this would not be the same. The functions `number_doubler` and `number_squarer` as defined here return lambda functions instead of performing the transformation directly. Basically, they return a reference to a function that performs the operation. To use them, you would need to call the returned function reference separately, which is not the intended behavior for this problem.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def apply_transformation(numbers, transform_function):` -> Defines the function interface and names the callable being tested.
- `# Your code here` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Given a new signature mixing `/` and `*`, classify valid and invalid calls.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Refactor a function with mutable default arguments to avoid shared state.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Write equivalent calls that pass the same values using different valid argument styles.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `function-signature`

### Related Topics
- Functions and Parameter Passing (`../../01_Master_Topic_Map.md#functions-and-parameter-passing`)
- Mutation and References (`../../01_Master_Topic_Map.md#mutation-and-references`)
- List and Dict Comprehensions (`../../01_Master_Topic_Map.md#list-and-dict-comprehensions`)
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 5: Sort by Rightmost Digit
<a id="problem-5-sort-by-rightmost-digit"></a>

### 1) Plain-English Restatement
Solve `Sort by Rightmost Digit` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Lambdas and Higher-Order Functions, Formatting and Type Conversions, Sorting and Key Functions
- Difficulty: Medium

### 3) Reliable Strategy
- Write the equivalent named function mentally, then compress it back to a lambda.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write an expression that sorts a list of integers based on their right-most digit.

Example:

```
mylist =  [5, 4, 21, 20, 39]
# Your expression here
print(mylist) # output: [20, 21, 4, 5, 39]
```

#### Original Solution (as provided)
```
mylist = [5, 4, 21, 20, 39]
mylist.sort(key=lambda x: x % 10)
print(mylist)  # [20, 21, 4, 5, 39]
```

Alternatively, using `sorted()`:

```
mylist = sorted([5, 4, 21, 20, 39], key=lambda x: x % 10)
print(mylist)  # [20, 21, 4, 5, 39]
```

Explanation: The key `lambda x: x % 10` extracts the rightmost digit of each number. The numbers are sorted by their rightmost digit in ascending order: 20 and 21 both end in 0 and 1 (20 < 21), then 4 and 5 (both end in 4 and 5), then 39 (ends in 9).

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `mylist =  [5, 4, 21, 20, 39]` -> Performs one of the required data/state transformations for this pattern.
- `# Your expression here` -> Performs one of the required data/state transformations for this pattern.
- `print(mylist) # output: [20, 21, 4, 5, 39]` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Sort by Rightmost Digit' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Sort by Rightmost Digit'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `higher-order-functions`

### Related Topics
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Sorting and Key Functions (`../../01_Master_Topic_Map.md#sorting-and-key-functions`)

### Related Problems
- Final Problem Set 1 Problem 12: File Processing with Line Filtering (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-12-file-processing-with-line-filtering)
- Final Problem Set 1 Problem 13: Unique Words and Text Processing (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-13-unique-words-and-text-processing)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 6: Mutable Default Argument Behavior
<a id="problem-6-mutable-default-argument-behavior"></a>

### 1) Plain-English Restatement
Solve `Mutable Default Argument Behavior` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Mutation and References, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What is the output of this code, and why?

```
def func(x=[1,2,3]):
    x.append(4)
    return x
 
print(func())
print(func(x=[5,6,7]))
print(func())
```

#### Original Solution (as provided)
Output:

```
[1, 2, 3, 4]
[5, 6, 7, 4]
[1, 2, 3, 4, 4]
```

Explanation: This demonstrates the **mutable default argument pitfall**.

- First call: `func()` uses the default list `[1, 2, 3]`, appends 4, returns `[1, 2, 3, 4]`. This default list is stored in memory.
- Second call: `func(x=[5, 6, 7])` creates a new list, appends 4, returns `[5, 6, 7, 4]`. This doesn’t affect the default.
- Third call: `func()` reuses the same default list from the first call, which is now `[1, 2, 3, 4]` (modified), appends 4, returns `[1, 2, 3, 4, 4]`.

The default list is created once at function definition time and reused across all calls.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(x=[1,2,3]):` -> Defines the function interface and names the callable being tested.
- `x.append(4)` -> Performs one of the required data/state transformations for this pattern.
- `return x` -> Returns the computed value directly to the caller.
- `print(func())` -> Displays the runtime output used for verification.
- `print(func(x=[5,6,7]))` -> Displays the runtime output used for verification.
- `print(func())` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Given a new signature mixing `/` and `*`, classify valid and invalid calls.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Refactor a function with mutable default arguments to avoid shared state.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Write equivalent calls that pass the same values using different valid argument styles.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `function-signature`

### Related Topics
- Functions and Parameter Passing (`../../01_Master_Topic_Map.md#functions-and-parameter-passing`)
- Mutation and References (`../../01_Master_Topic_Map.md#mutation-and-references`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 7: Extended Slice Assignment
<a id="problem-7-extended-slice-assignment"></a>

### 1) Plain-English Restatement
Solve `Extended Slice Assignment` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Slicing and Indexing
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What happens when you run this code?

```
lst = [1, 2, 3, 4, 5]
lst[1:4:2] = [10, 20]
print(lst)
```

#### Original Solution (as provided)
Output:

```
[1, 10, 3, 20, 5]
```

Explanation: The slice `lst[1:4:2]` selects elements at indices 1 and 3 (step of 2 from index 1 to 4, exclusive). This selects the elements at positions 1 and 3, which are 2 and 4. The assignment `[10, 20]` replaces these two elements with 10 and 20 respectively, resulting in `[1, 10, 3, 20, 5]`.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `lst = [1, 2, 3, 4, 5]` -> Performs one of the required data/state transformations for this pattern.
- `lst[1:4:2] = [10, 20]` -> Performs one of the required data/state transformations for this pattern.
- `print(lst)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Extended Slice Assignment' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Extended Slice Assignment'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 8: Unpacking and Sorting
<a id="problem-8-unpacking-and-sorting"></a>

### 1) Plain-English Restatement
Solve `Unpacking and Sorting` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Sorting and Key Functions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What is the output of this code?

```
d = [4, 1, 6]
lst = [*d, *sorted(d)]
print(lst)
```

#### Original Solution (as provided)
Output:

```
[4, 1, 6, 1, 4, 6]
```

Explanation: The list `d` is `[4, 1, 6]`. The expression `[*d, *sorted(d)]` unpacks `d` (giving `4, 1, 6`) and then unpacks `sorted(d)` (which is `[1, 4, 6]`, giving `1, 4, 6`). These are combined into a single list: `[4, 1, 6, 1, 4, 6]`.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `d = [4, 1, 6]` -> Performs one of the required data/state transformations for this pattern.
- `lst = [*d, *sorted(d)]` -> Performs one of the required data/state transformations for this pattern.
- `print(lst)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Unpacking and Sorting' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Unpacking and Sorting'.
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

## Problem 9: Multiple Slice Reversal
<a id="problem-9-multiple-slice-reversal"></a>

### 1) Plain-English Restatement
Solve `Multiple Slice Reversal` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Slicing and Indexing
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What is printed and why?

```
lst = [1, 2, 3, 4, 5]
new_lst = lst[::-1][:3][::-1]
print(new_lst)
```

#### Original Solution (as provided)
Output:

```
[3, 4, 5]
```

Explanation:

- `lst[::-1]` reverses the list: `[5, 4, 3, 2, 1]`
- `[:3]` takes the first 3 elements: `[5, 4, 3]`
- `[::-1]` reverses again: `[3, 4, 5]`

The operations are applied left to right (chained slicing).

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `lst = [1, 2, 3, 4, 5]` -> Performs one of the required data/state transformations for this pattern.
- `new_lst = lst[::-1][:3][::-1]` -> Performs one of the required data/state transformations for this pattern.
- `print(new_lst)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Multiple Slice Reversal' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Multiple Slice Reversal'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 10: Closure with Default Parameter
<a id="problem-10-closure-with-default-parameter"></a>

### 1) Plain-English Restatement
Solve `Closure with Default Parameter` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Closures and State, Formatting and Type Conversions, Object-Oriented Programming
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What is the output of this code?

```
def create_multipliers():
    multipliers = []
    for i in range(3):
        def multiplier(x, i=i):
            return x * i
        multipliers.append(multiplier)
    return multipliers
 
funcs = create_multipliers()
print([f(2) for f in funcs])
```

#### Original Solution (as provided)
Output:

```
[0, 2, 4]
```

Explanation: The key here is the default parameter `i=i` in the function definition. This captures the current value of the loop variable `i` at the time the function is defined.

- When `i=0`: the function multiplies by 0, so `f(2)` returns `2 * 0 = 0`
- When `i=1`: the function multiplies by 1, so `f(2)` returns `2 * 1 = 2`
- When `i=2`: the function multiplies by 2, so `f(2)` returns `2 * 2 = 4`

If the function definition for `multiplier` did not include the default parameter `i=i`, then this could produce a situation referred to as a “late binding” closure, where all functions would use the final value of `i` (which would be 2), resulting in the print statement `print([f(2) for f in funcs])` to output `[4, 4, 4]`

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def create_multipliers():` -> Defines the function interface and names the callable being tested.
- `multipliers = []` -> Performs one of the required data/state transformations for this pattern.
- `for i in range(3):` -> Iterates through data/state to build the final result step by step.
- `def multiplier(x, i=i):` -> Defines the function interface and names the callable being tested.
- `return x * i` -> Returns the computed value directly to the caller.
- `multipliers.append(multiplier)` -> Performs one of the required data/state transformations for this pattern.
- `return multipliers` -> Returns the computed value directly to the caller.
- `funcs = create_multipliers()` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Given a new signature mixing `/` and `*`, classify valid and invalid calls.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Refactor a function with mutable default arguments to avoid shared state.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Write equivalent calls that pass the same values using different valid argument styles.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `function-signature`

### Related Topics
- Functions and Parameter Passing (`../../01_Master_Topic_Map.md#functions-and-parameter-passing`)
- Closures and State (`../../01_Master_Topic_Map.md#closures-and-state`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 11: Multiple Sorts
<a id="problem-11-multiple-sorts"></a>

### 1) Plain-English Restatement
Solve `Multiple Sorts` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Lambdas and Higher-Order Functions, Formatting and Type Conversions, Sorting and Key Functions
- Difficulty: Medium

### 3) Reliable Strategy
- Write the equivalent named function mentally, then compress it back to a lambda.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What does this code print?

```
items = [(4, 444), (1, 11), (3, 3333)]
sorted_items = sorted(sorted(items, key=lambda x: x[1]), key=lambda x: x[0])
print(sorted_items)
```

#### Original Solution (as provided)
Output:

```
[(1, 11), (3, 3333), (4, 444)]
```

Explanation: The code performs two sorts:

- First `sorted(items, key=lambda x: x[1])` sorts by the second element (444, 11, 3333): `[(1, 11), (3, 3333), (4, 444)]`
- Then `sorted(..., key=lambda x: x[0])` sorts by the first element (1, 3, 4): `[(1, 11), (3, 3333), (4, 444)]`

The final sort is the one that matters since it overwrites the previous ordering. The items are sorted by their first element in ascending order.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `items = [(4, 444), (1, 11), (3, 3333)]` -> Performs one of the required data/state transformations for this pattern.
- `sorted_items = sorted(sorted(items, key=lambda x: x[1]), key=lambda x: x[0])` -> Builds an inline function expression for transformation or filtering.
- `print(sorted_items)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Multiple Sorts' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Multiple Sorts'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `higher-order-functions`

### Related Topics
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Sorting and Key Functions (`../../01_Master_Topic_Map.md#sorting-and-key-functions`)

### Related Problems
- Final Problem Set 1 Problem 12: File Processing with Line Filtering (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-12-file-processing-with-line-filtering)
- Final Problem Set 1 Problem 13: Unique Words and Text Processing (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-13-unique-words-and-text-processing)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 12: List Comprehension with Sorted
<a id="problem-12-list-comprehension-with-sorted"></a>

### 1) Plain-English Restatement
Solve `List Comprehension with Sorted` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: List and Dict Comprehensions, Formatting and Type Conversions, Slicing and Indexing, Sorting and Key Functions
- Difficulty: Medium

### 3) Reliable Strategy
- Translate comprehension into explicit loop logic, then verify filter and transform order.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What’s the output of this code?

```
items = [11, 22, 33, 44, 55]
counts = [1, 2, 3, 4, 5]
result = [(items[i], counts[i]) for i in range(len(sorted(items, reverse=True)))]
print(result)
```

#### Original Solution (as provided)
Output:

```
[(11, 1), (22, 2), (33, 3), (44, 4), (55, 5)]
```

Explanation: The `len(sorted(items, reverse=True))` evaluates to `len([55, 44, 33, 22, 11])`, which is 5. So the range is `range(5)` which gives indices 0, 1, 2, 3, 4. The list comprehension creates tuples by pairing items and counts at each index: `(items[0], counts[0])`, `(items[1], counts[1])`, etc. The `sorted()` call is only used to determine the length, not to reorder the result.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `items = [11, 22, 33, 44, 55]` -> Performs one of the required data/state transformations for this pattern.
- `counts = [1, 2, 3, 4, 5]` -> Performs one of the required data/state transformations for this pattern.
- `result = [(items[i], counts[i]) for i in range(len(sorted(items, reverse=True)))]` -> Performs one of the required data/state transformations for this pattern.
- `print(result)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'List Comprehension with Sorted' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'List Comprehension with Sorted'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `comprehension`

### Related Topics
- List and Dict Comprehensions (`../../01_Master_Topic_Map.md#list-and-dict-comprehensions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)
- Sorting and Key Functions (`../../01_Master_Topic_Map.md#sorting-and-key-functions`)

### Related Problems
- Final Problem Set 1 Problem 4: Nested Generator Expression Sum (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-4-nested-generator-expression-sum)
- Final Problem Set 1 Problem 5: Generator Comprehension with Tuples (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-5-generator-comprehension-with-tuples)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 13: List Copy in Function
<a id="problem-13-list-copy-in-function"></a>

### 1) Plain-English Restatement
Solve `List Copy in Function` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What’s printed and why?

```
def func(items, value):
    items.append(value)
    return items
 
numbers = [1, 2, 3]
print(func(numbers[:], 4))
print(numbers)
```

#### Original Solution (as provided)
Output:

```
[1, 2, 3, 4]
[1, 2, 3]
```

Explanation: The key here is `numbers[:]`, which creates a shallow copy of the list. When `func(numbers[:], 4)` is called, the function receives a copy of the list, not the original. The function appends 4 to the copy and returns it. The original `numbers` list remains unchanged because the function modified only the copy, not the original.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(items, value):` -> Defines the function interface and names the callable being tested.
- `items.append(value)` -> Performs one of the required data/state transformations for this pattern.
- `return items` -> Returns the computed value directly to the caller.
- `numbers = [1, 2, 3]` -> Performs one of the required data/state transformations for this pattern.
- `print(func(numbers[:], 4))` -> Displays the runtime output used for verification.
- `print(numbers)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'List Copy in Function' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'List Copy in Function'.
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

## Problem 14: In-place List Sort in Slice
<a id="problem-14-in-place-list-sort-in-slice"></a>

### 1) Plain-English Restatement
Solve `In-place List Sort in Slice` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Slicing and Indexing, Sorting and Key Functions
- Difficulty: Medium

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What’s printed?

```
mylist = [1, 2, 3, 4, 5]
mylist[1:4] = sorted(mylist[1:4], reverse=True)
print(mylist)
```

#### Original Solution (as provided)
Output:

```
[1, 4, 3, 2, 5]
```

Explanation:

- `mylist[1:4]` is the slice `[2, 3, 4]`
- `sorted([2, 3, 4], reverse=True)` returns `[4, 3, 2]`
- The assignment `mylist[1:4] = [4, 3, 2]` replaces the slice with the sorted (reversed) elements
- The result is `[1, 4, 3, 2, 5]`

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `mylist = [1, 2, 3, 4, 5]` -> Performs one of the required data/state transformations for this pattern.
- `mylist[1:4] = sorted(mylist[1:4], reverse=True)` -> Performs one of the required data/state transformations for this pattern.
- `print(mylist)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'In-place List Sort in Slice' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'In-place List Sort in Slice'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)
- Sorting and Key Functions (`../../01_Master_Topic_Map.md#sorting-and-key-functions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 15: Sorted and Reversed
<a id="problem-15-sorted-and-reversed"></a>

### 1) Plain-English Restatement
Solve `Sorted and Reversed` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Sorting and Key Functions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What’s the output of this code?

```
nums1 = list(range(5))
nums2 = sorted(nums1, reverse=True)[::-1]
print(nums1)
print(nums2)
```

#### Original Solution (as provided)
Output:

```
[0, 1, 2, 3, 4]
[0, 1, 2, 3, 4]
```

Explanation:

- `list(range(5))` creates `[0, 1, 2, 3, 4]` and assigns it to `nums1`
- `sorted(nums1, reverse=True)` sorts it in descending order: `[4, 3, 2, 1, 0]`
- `[::-1]` reverses this sorted list: `[0, 1, 2, 3, 4]`
- So `nums2` is `[0, 1, 2, 3, 4]`
- Both `nums1` and `nums2` are the same

Note that `sorted()` creates a new list, so `nums1` is not modified. Both variables end up with the same list contents.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `nums1 = list(range(5))` -> Performs one of the required data/state transformations for this pattern.
- `nums2 = sorted(nums1, reverse=True)[::-1]` -> Performs one of the required data/state transformations for this pattern.
- `print(nums1)` -> Displays the runtime output used for verification.
- `print(nums2)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Sorted and Reversed' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Sorted and Reversed'.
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
