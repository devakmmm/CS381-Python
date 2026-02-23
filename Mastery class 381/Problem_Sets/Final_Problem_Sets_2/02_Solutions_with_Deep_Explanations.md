# Final Problem Set 2 - Solutions with Deep Explanations

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/final-problem-sets2

## Problem 1: Transform Strings Lambda
<a id="problem-1-transform-strings-lambda"></a>

### 1) Plain-English Restatement
Solve `Transform Strings Lambda` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Mutation and References, List and Dict Comprehensions, Lambdas and Higher-Order Functions, Formatting and Type Conversions, Slicing and Indexing
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a lambda function `transform_strings` that accepts a list of strings and returns a new list where each string is reversed if its length is even, otherwise it should be converted to uppercase.

Example Usage:

```
transform_strings = # define your lambda here
print(transform_strings(["hello", "world", "python", "is", "fun"]))
# Expected Output: ['HELLO', 'WORLD', 'nohtyp', 'si', 'FUN']
```

#### Original Solution (as provided)
```
transform_strings = lambda strings: [s[::-1] if len(s) % 2 == 0 else s.upper() for s in strings]
```

Explanation: The lambda uses a list comprehension to iterate through each string. For each string, if its length is even (`len(s) % 2 == 0`), the string is reversed using slice notation `s[::-1]`. Otherwise, the string is converted to uppercase. The result is a new list with the transformed strings.

The above expression is equivalent to the following function definition:

```
def transform_strings(strings):
    return [s[::-1] if len(s) % 2 == 0 else s.upper() for s in strings]
```

**Bonus:** Would the below alternative approach work the same way?

```
def transform_strings():
    return lambda strings: [s[::-1] if len(s) % 2 == 0 else s.upper() for s in strings]
```

**Answer to bonus:** No, this would not be the same. This function returns a **function reference** (a lambda) rather than returning the **expression result directly** (the transformed list). When you call `transform_strings(["hello", "world"])`, it returns a reference to a function, not the transformed list. To get the actual result, you would need to call the returned function separately:

```
transform_func = transform_strings()
result = transform_func(["hello", "world"])  # Call the returned lambda
```

Whereas what we want is to get the result directly, as such:

```
result = transform_strings(["hello", "world"])
```

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `transform_strings = # define your lambda here` -> Builds an inline function expression for transformation or filtering.
- `print(transform_strings(["hello", "world", "python", "is", "fun"]))` -> Displays the runtime output used for verification.
- `# Expected Output: ['HELLO', 'WORLD', 'nohtyp', 'si', 'FUN']` -> Performs one of the required data/state transformations for this pattern.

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
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Midterm Problem Set 2 Problem 1: Args and Kwargs Output (../Midterm_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-args-and-kwargs-output)

## Problem 2: Filter and Transform Lambda
<a id="problem-2-filter-and-transform-lambda"></a>

### 1) Plain-English Restatement
Solve `Filter and Transform Lambda` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: List and Dict Comprehensions, Lambdas and Higher-Order Functions, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Translate comprehension into explicit loop logic, then verify filter and transform order.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a lambda function `filter_and_transform` that accepts a list of integers, an integer `threshold`, and returns a new list where:

- All odd numbers are squared.
- All even numbers are doubled.
- The returned list should not contain numbers less than the given `threshold`.

```
print(filter_and_transform([5, 12, 8, 15, 3, 20], 10))
# Expected Output: [25, 24, 16, 225, 40]
```

#### Original Solution (as provided)
```
filter_and_transform = lambda nums, threshold: [n**2 if n % 2 == 1 else n * 2 for n in nums if (n**2 if n % 2 == 1 else n * 2) >= threshold]
```

Explanation: The lambda uses a list comprehension that first transforms each number (odd numbers are squared, even numbers are doubled), then filters the result to keep only numbers >= 10. Since the transformation needs to be checked in the filter condition, the transformation logic is repeated.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(filter_and_transform([5, 12, 8, 15, 3, 20], 10))` -> Displays the runtime output used for verification.
- `# Expected Output: [25, 24, 16, 225, 40]` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Filter and Transform Lambda' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Filter and Transform Lambda'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `comprehension`

### Related Topics
- List and Dict Comprehensions (`../../01_Master_Topic_Map.md#list-and-dict-comprehensions`)
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 4: Nested Generator Expression Sum (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-4-nested-generator-expression-sum)
- Final Problem Set 1 Problem 5: Generator Comprehension with Tuples (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-5-generator-comprehension-with-tuples)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 3: Count Vowels Lambda
<a id="problem-3-count-vowels-lambda"></a>

### 1) Plain-English Restatement
Solve `Count Vowels Lambda` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Lambdas and Higher-Order Functions, Generators and Coroutines, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Write the equivalent named function mentally, then compress it back to a lambda.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a lambda function `count_vowels` that accepts a string and returns the count of vowels (a, e, i, o, u) in the string.

```
print(count_vowels("Hello, World!"))
# Expected Output: 3
```

#### Original Solution (as provided)
```
count_vowels = lambda s: sum(1 for c in s.lower() if c in 'aeiou')
```

Explanation: The lambda converts the string to lowercase and uses a generator expression within `sum()` to count characters that are vowels. The expression `1 for c in s.lower() if c in 'aeiou'` yields 1 for each vowel found, and `sum()` adds them up to get the total count.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(count_vowels("Hello, World!"))` -> Displays the runtime output used for verification.
- `# Expected Output: 3` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Count Vowels Lambda' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Count Vowels Lambda'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `higher-order-functions`

### Related Topics
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Generators and Coroutines (`../../01_Master_Topic_Map.md#generators-and-coroutines`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 12: File Processing with Line Filtering (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-12-file-processing-with-line-filtering)
- Final Problem Set 1 Problem 13: Unique Words and Text Processing (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-13-unique-words-and-text-processing)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 4: Filter Dictionary Lambda
<a id="problem-4-filter-dictionary-lambda"></a>

### 1) Plain-English Restatement
Solve `Filter Dictionary Lambda` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: List and Dict Comprehensions, Lambdas and Higher-Order Functions, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Translate comprehension into explicit loop logic, then verify filter and transform order.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a lambda function `filter_dict` that accepts a dictionary and returns a new dictionary containing only key-value pairs where the key’s paired value is greater than a given threshold.

Example Usage:

```
print(filter_dict({'apple': 10, 'dog': 2, 'banana': 7}, 4))
# Expected Output: {'apple': 10, 'banana': 7}
```

#### Original Solution (as provided)
```
filter_dict = lambda d, threshold: {k: v for k, v in d.items() if v > threshold}
```

Explanation: The lambda uses a dictionary comprehension to iterate through the key-value pairs in the dictionary. It keeps only the pairs where the value (`v`) is greater than the threshold. The result is a new dictionary containing only the filtered key-value pairs.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(filter_dict({'apple': 10, 'dog': 2, 'banana': 7}, 4))` -> Displays the runtime output used for verification.
- `# Expected Output: {'apple': 10, 'banana': 7}` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Filter Dictionary Lambda' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Filter Dictionary Lambda'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `comprehension`

### Related Topics
- List and Dict Comprehensions (`../../01_Master_Topic_Map.md#list-and-dict-comprehensions`)
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 4: Nested Generator Expression Sum (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-4-nested-generator-expression-sum)
- Final Problem Set 1 Problem 5: Generator Comprehension with Tuples (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-5-generator-comprehension-with-tuples)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 5: Alternate Case Lambda
<a id="problem-5-alternate-case-lambda"></a>

### 1) Plain-English Restatement
Solve `Alternate Case Lambda` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Lambdas and Higher-Order Functions, Formatting and Type Conversions, Slicing and Indexing, Object-Oriented Programming
- Difficulty: Easy

### 3) Reliable Strategy
- Write the equivalent named function mentally, then compress it back to a lambda.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a lambda function `alternate_case` that accepts a string and returns a new string where characters at even indices are uppercase and odd indices are lowercase.

Example Usage:

```
print(alternate_case("python"))
# Expected Output: "PyThOn"
```

#### Original Solution (as provided)
```
alternate_case = lambda s: ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(s))
```

Explanation: The lambda uses `enumerate()` to get both the index and character from the string. For each character, if its index is even, it’s converted to uppercase; otherwise, it’s converted to lowercase. The `join()` method concatenates all transformed characters back into a single string.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(alternate_case("python"))` -> Displays the runtime output used for verification.
- `# Expected Output: "PyThOn"` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Alternate Case Lambda' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Alternate Case Lambda'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `higher-order-functions`

### Related Topics
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Slicing and Indexing (`../../01_Master_Topic_Map.md#slicing-and-indexing`)
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Final Problem Set 1 Problem 12: File Processing with Line Filtering (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-12-file-processing-with-line-filtering)
- Final Problem Set 1 Problem 13: Unique Words and Text Processing (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-13-unique-words-and-text-processing)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 6: Group by Parity Lambda
<a id="problem-6-group-by-parity-lambda"></a>

### 1) Plain-English Restatement
Solve `Group by Parity Lambda` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: List and Dict Comprehensions, Lambdas and Higher-Order Functions, Formatting and Type Conversions, Sorting and Key Functions
- Difficulty: Medium

### 3) Reliable Strategy
- Translate comprehension into explicit loop logic, then verify filter and transform order.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Write a lambda function `group_by_parity` that accepts a list of integers and returns a tuple of two lists: the first containing all even numbers, the second containing all odd numbers, both sorted in ascending order.

Example Usage:

```
print(group_by_parity([3, 1, 4, 1, 5, 9, 2, 6]))
# Expected Output: ([2, 4, 6], [1, 1, 3, 5, 9])
```

#### Original Solution (as provided)
```
group_by_parity = lambda nums: (sorted([n for n in nums if n % 2 == 0]), sorted([n for n in nums if n % 2 == 1]))
```

Explanation: The lambda returns a tuple of two lists. The first list comprehension filters for even numbers (`n % 2 == 0`) and sorts them. The second list comprehension filters for odd numbers (`n % 2 == 1`) and sorts them. Both lists are returned as a tuple.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(group_by_parity([3, 1, 4, 1, 5, 9, 2, 6]))` -> Displays the runtime output used for verification.
- `# Expected Output: ([2, 4, 6], [1, 1, 3, 5, 9])` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Group by Parity Lambda' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Group by Parity Lambda'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `comprehension`

### Related Topics
- List and Dict Comprehensions (`../../01_Master_Topic_Map.md#list-and-dict-comprehensions`)
- Lambdas and Higher-Order Functions (`../../01_Master_Topic_Map.md#lambdas-and-higher-order-functions`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Sorting and Key Functions (`../../01_Master_Topic_Map.md#sorting-and-key-functions`)

### Related Problems
- Final Problem Set 1 Problem 4: Nested Generator Expression Sum (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-4-nested-generator-expression-sum)
- Final Problem Set 1 Problem 5: Generator Comprehension with Tuples (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-5-generator-comprehension-with-tuples)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)
