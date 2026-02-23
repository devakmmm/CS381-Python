# Midterm Problem Set 2 - Solutions with Deep Explanations

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/midterm-problem-sets2

## Problem 1: Args and Kwargs Output
<a id="problem-1-args-and-kwargs-output"></a>

### 1) Plain-English Restatement
Solve `Args and Kwargs Output` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Given the following code, what will be the output?

```
def func(*args, **kwargs):
    print(args)
    print(kwargs)
 
func(1, 2, 3, a=4, b=5)
```

#### Original Solution (as provided)
Output:

```
(1, 2, 3)
{'a': 4, 'b': 5}
```

Explanation: `*args` captures all positional arguments as a tuple `(1, 2, 3)`. `**kwargs` captures all keyword arguments as a dictionary `{'a': 4, 'b': 5}`.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(*args, **kwargs):` -> Defines the function interface and names the callable being tested.
- `print(args)` -> Displays the runtime output used for verification.
- `print(kwargs)` -> Displays the runtime output used for verification.
- `func(1, 2, 3, a=4, b=5)` -> Performs one of the required data/state transformations for this pattern.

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
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 2: Parameter Passing
<a id="problem-2-parameter-passing"></a>

### 1) Plain-English Restatement
Solve `Parameter Passing` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Analyze the following code and explain the output:

```
def func(a, *args, b):
    print(a, args, b)
 
func(1, 2, 3, 4)
```

#### Original Solution (as provided)
This call will result in an error:

```
func() missing 1 required keyword-only argument: 'b'
```

Explanation: The parameter `b` comes after `*args`, making it a keyword-only parameter, even if it is not explicitly declared with a default assignment. It must be provided explicitly as a keyword argument when called. The correct call would be: `func(1, 2, 3, b=some_value)`, eg. `func(1, 2, 3, b=4)`.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(a, *args, b):` -> Defines the function interface and names the callable being tested.
- `print(a, args, b)` -> Displays the runtime output used for verification.
- `func(1, 2, 3, 4)` -> Performs one of the required data/state transformations for this pattern.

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
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 3: Parameter Passing
<a id="problem-3-parameter-passing"></a>

### 1) Plain-English Restatement
Solve `Parameter Passing` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Determine whether the following function definition is valid. If not, explain why:

```
def func(a, b, /, c, *, d):
    return a + b + c + d
```

#### Original Solution (as provided)
Yes, this function definition is valid.

Explanation: The `/` indicates that parameters `a` and `b` are positional-only (can only be passed by position, not as keywords). The `*` indicates that parameter `d` is keyword-only (must be passed as a keyword argument). Parameter `c` is positional-or-keyword (can be passed either way). This is a valid function signature.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(a, b, /, c, *, d):` -> Defines the function interface and names the callable being tested.
- `return a + b + c + d` -> Returns the computed value directly to the caller.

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

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 4: Parameter Passing
<a id="problem-4-parameter-passing"></a>

### 1) Plain-English Restatement
Solve `Parameter Passing` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Is there an error in any of the calls to `func`? Why? If not, what is the output for each call to `func`?

```
def func(a, /, b, *, c):
    return a + b + c
 
func(1, 2, 3)
func(a=1, b=3, c=3)
func(1, b=2, c=3)
func(1, 2, c=3)
```

#### Original Solution (as provided)
**Call 1**: `func(1, 2, 3)` → **ERROR**: `func() takes 2 positional arguments but 3 were given`. The third argument provided is positional, but the function defines `c` as keyword-only.

**Call 2**: `func(a=1, b=3, c=3)` → **ERROR**: `func() got some positional-only arguments passed as keyword arguments: 'a'`. Parameter `a` is defined as positional-only and cannot be passed as a keyword.

**Call 3**: `func(1, b=2, c=3)` → **Output: 6**. This is correct: `a=1` (positional-only), `b=2` (positional-or-keyword), `c=3` (keyword-only).

**Call 4**: `func(1, 2, c=3)` → **Output: 6**. This is also correct: `a=1` (positional-only), `b=2` (positional-or-keyword), `c=3` (keyword-only).

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(a, /, b, *, c):` -> Defines the function interface and names the callable being tested.
- `return a + b + c` -> Returns the computed value directly to the caller.
- `func(1, 2, 3)` -> Performs one of the required data/state transformations for this pattern.
- `func(a=1, b=3, c=3)` -> Performs one of the required data/state transformations for this pattern.
- `func(1, b=2, c=3)` -> Performs one of the required data/state transformations for this pattern.
- `func(1, 2, c=3)` -> Performs one of the required data/state transformations for this pattern.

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

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 5: Parameter Passing
<a id="problem-5-parameter-passing"></a>

### 1) Plain-English Restatement
Solve `Parameter Passing` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Analyze the following code and explain the behavior:

```
def func(a, b, /):
    return a + b
 
print(func(1, 2))
print(func(a=1, b=2))
```

#### Original Solution (as provided)
**First call**: `func(1, 2)` → **Output: 3**. This works because both arguments are passed positionally.

**Second call**: `func(a=1, b=2)` → **ERROR**: `func() got some positional-only arguments passed as keyword arguments: 'a', 'b'`. Since both parameters are positional-only (marked with `/`), they cannot be passed as keyword arguments.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(a, b, /):` -> Defines the function interface and names the callable being tested.
- `return a + b` -> Returns the computed value directly to the caller.
- `print(func(1, 2))` -> Displays the runtime output used for verification.
- `print(func(a=1, b=2))` -> Displays the runtime output used for verification.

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
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 6: Parameter Passing
<a id="problem-6-parameter-passing"></a>

### 1) Plain-English Restatement
Solve `Parameter Passing` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Determine if the following function works as expected. Explain:

```
def func(*, a, b):
    return a * b
 
print(func(a=3, b=4))
print(func(3, 4))
```

#### Original Solution (as provided)
**First call**: `func(a=3, b=4)` → **Output: 12**. This works because both arguments are passed as keyword arguments, which is required.

**Second call**: `func(3, 4)` → **ERROR**: `func() takes 0 positional arguments but 2 were given`. Since both parameters are keyword-only (there’s nothing before the `*`), they cannot be passed positionally.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(*, a, b):` -> Defines the function interface and names the callable being tested.
- `return a * b` -> Returns the computed value directly to the caller.
- `print(func(a=3, b=4))` -> Displays the runtime output used for verification.
- `print(func(3, 4))` -> Displays the runtime output used for verification.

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
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 7: Default Parameter Values
<a id="problem-7-default-parameter-values"></a>

### 1) Plain-English Restatement
Solve `Default Parameter Values` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What is the output of the following code? Explain:

```
def func(x, y=10):
    return x * y
 
print(func(5))
print(func(5, 20))
```

#### Original Solution (as provided)
**First call**: `func(5)` → **Output: 50**. Since `y` has a default value of 10, when not provided, it uses 10. So `5 * 10 = 50`.

**Second call**: `func(5, 20)` → **Output: 100**. The value 20 is passed for `y`, so `5 * 20 = 100`.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(x, y=10):` -> Defines the function interface and names the callable being tested.
- `return x * y` -> Returns the computed value directly to the caller.
- `print(func(5))` -> Displays the runtime output used for verification.
- `print(func(5, 20))` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Default Parameter Values' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Default Parameter Values'.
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

## Problem 8: Parameter Order
<a id="problem-8-parameter-order"></a>

### 1) Plain-English Restatement
Solve `Parameter Order` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Does the following function definition contain any errors? If so, describe them:

```
def func(a=1, b):
    return a + b
```

#### Original Solution (as provided)
Yes, this function definition contains a **SyntaxError**: `non-default argument follows default argument`.

Explanation: In Python, parameters with default values must come after parameters without default values. Parameter `a` has a default value (1), but parameter `b` does not. This violates the rule. The correct order would be:

```
def func(b, a=1):
    return a + b
```

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(a=1, b):` -> Defines the function interface and names the callable being tested.
- `return a + b` -> Returns the computed value directly to the caller.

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

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)

## Problem 9: Mutable Default Argument Pitfall
<a id="problem-9-mutable-default-argument-pitfall"></a>

### 1) Plain-English Restatement
Solve `Mutable Default Argument Pitfall` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Mutation and References, Formatting and Type Conversions, Object-Oriented Programming
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Explain the behavior of the following code. Is there any potential pitfall associated with having a keyword argument being assigned a mutable value as a default?

```
def func(a, mylist=[]):
    mylist.append(a)
    return mylist
 
print(func(1))
print(func(2))
```

#### Original Solution (as provided)
Output:

```
[1]
[1, 2]
```

Explanation: This demonstrates the **mutable default argument pitfall**. Default arguments are created once when the function is defined, not each time it’s called. Since `mylist=[]` is a mutable object (a list), the same list object is reused across all function calls. When the function is called the first time, 1 is appended to the empty list, creating `[1]`. On the second call, the same list object is used (now containing `[1]`), and 2 is appended to it, resulting in `[1, 2]`.

To avoid this pitfall, use `None` as the default and create a new list inside the function:

```
def func(a, mylist=None):
    if mylist is None:
        mylist = []
    mylist.append(a)
    return mylist
```

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `def func(a, mylist=[]):` -> Defines the function interface and names the callable being tested.
- `mylist.append(a)` -> Performs one of the required data/state transformations for this pattern.
- `return mylist` -> Returns the computed value directly to the caller.
- `print(func(1))` -> Displays the runtime output used for verification.
- `print(func(2))` -> Displays the runtime output used for verification.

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
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 10: Memoization Function (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-10-memoization-function)
- Final Problem Set 2 Problem 1: Transform Strings Lambda (../Final_Problem_Sets_2/02_Solutions_with_Deep_Explanations.md#problem-1-transform-strings-lambda)
