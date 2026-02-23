# Midterm Problem Set 3 - Solutions with Deep Explanations

- Source page: https://qccs.pages.dev/notes/csci-381-python/review/midterm-problem-sets3

## Problem 1: Assignment Expression Syntax
<a id="problem-1-assignment-expression-syntax"></a>

### 1) Plain-English Restatement
Solve `Assignment Expression Syntax` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Assignment Expressions (Walrus)
- Difficulty: Medium

### 3) Reliable Strategy
- Separate assignment-expression semantics from normal assignment statements and check expression context validity.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Is there a difference between these two lines of code? Would they result in an runtime error?

```
x = (a = 5)
```

```
x = a = 5
```

#### Original Solution (as provided)
Yes, there is a significant difference.

**First line**: `x = (a = 5)` → **SyntaxError**: `invalid syntax`. This is a syntax error because the `=` operator (assignment) cannot be used inside parentheses without the walrus operator `:=`. Standard assignment `=` is a statement, not an expression.

**Second line**: `x = a = 5` → **Valid**. This is chained assignment. Both `x` and `a` are assigned the value 5.

Explanation: The first line would need to use the walrus operator to work: `x = (a := 5)`, which assigns 5 to `a` and then assigns that value to `x`.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `x = (a = 5)` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Assignment Expression Syntax' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Assignment Expression Syntax'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `assignment-expression`

### Related Topics
- Assignment Expressions (Walrus) (`../../01_Master_Topic_Map.md#assignment-expressions-walrus`)

### Related Problems
- Midterm Problem Set 3 Problem 2: Walrus Operator and Assignment (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-2-walrus-operator-and-assignment)
- Midterm Problem Set 3 Problem 3: Walrus Operator in Print statement (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-3-walrus-operator-in-print-statement)
- Midterm Problem Set 3 Problem 4: While Loop with Assignment (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-4-while-loop-with-assignment)

## Problem 2: Walrus Operator and Assignment
<a id="problem-2-walrus-operator-and-assignment"></a>

### 1) Plain-English Restatement
Solve `Walrus Operator and Assignment` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Assignment Expressions (Walrus), Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Separate assignment-expression semantics from normal assignment statements and check expression context validity.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What is the final value of `a`?

```
print(a := 10)
a = 20
print(a := a + 5)
```

#### Original Solution (as provided)
Output:

```
10
25
```

The value of `a` after all statements is **25**.

Explanation:

- `print(a := 10)` uses the walrus operator to assign 10 to `a` and print it, outputting 10.
- `a = 20` reassigns `a` to 20.
- `print(a := a + 5)` uses the walrus operator to assign `a + 5` (which is 25) to `a` and prints it, outputting 25.

So the final value of `a` is 25.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(a := 10)` -> Displays the runtime output used for verification.
- `a = 20` -> Performs one of the required data/state transformations for this pattern.
- `print(a := a + 5)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Walrus Operator and Assignment' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Walrus Operator and Assignment'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `assignment-expression`

### Related Topics
- Assignment Expressions (Walrus) (`../../01_Master_Topic_Map.md#assignment-expressions-walrus`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Midterm Problem Set 3 Problem 1: Assignment Expression Syntax (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-1-assignment-expression-syntax)
- Midterm Problem Set 3 Problem 3: Walrus Operator in Print statement (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-3-walrus-operator-in-print-statement)
- Midterm Problem Set 3 Problem 4: While Loop with Assignment (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-4-while-loop-with-assignment)

## Problem 3: Walrus Operator in Print statement
<a id="problem-3-walrus-operator-in-print-statement"></a>

### 1) Plain-English Restatement
Solve `Walrus Operator in Print statement` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Assignment Expressions (Walrus), Formatting and Type Conversions
- Difficulty: Medium

### 3) Reliable Strategy
- Separate assignment-expression semantics from normal assignment statements and check expression context validity.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What is the output of this code? Explain the difference between the two approaches. Any errors?

```
# Approach 1
print(a = 7)
 
# Approach 2
print(a := 7)
```

#### Original Solution (as provided)
**Approach 1**: `print(a = 7)` → **SyntaxError**: `invalid syntax`. This is invalid because `=` is used for assignment, which is a statement, not an expression. It cannot be used as an argument to a function.

**Approach 2**: `print(a := 7)` → **Output: 7**. This works correctly. The walrus operator `:=` is an assignment expression that assigns 7 to `a` and also returns the value 7, which is then printed. The variable `a` is created with the value 7.

Explanation: The key difference is that `:=` (walrus operator) is an expression that returns a value, while `=` is only a statement that doesn’t return a value.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `# Approach 1` -> Performs one of the required data/state transformations for this pattern.
- `print(a = 7)` -> Displays the runtime output used for verification.
- `# Approach 2` -> Performs one of the required data/state transformations for this pattern.
- `print(a := 7)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Walrus Operator in Print statement' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Walrus Operator in Print statement'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `assignment-expression`

### Related Topics
- Assignment Expressions (Walrus) (`../../01_Master_Topic_Map.md#assignment-expressions-walrus`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)

### Related Problems
- Midterm Problem Set 3 Problem 1: Assignment Expression Syntax (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-1-assignment-expression-syntax)
- Midterm Problem Set 3 Problem 2: Walrus Operator and Assignment (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-2-walrus-operator-and-assignment)
- Midterm Problem Set 3 Problem 4: While Loop with Assignment (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-4-while-loop-with-assignment)

## Problem 4: While Loop with Assignment
<a id="problem-4-while-loop-with-assignment"></a>

### 1) Plain-English Restatement
Solve `While Loop with Assignment` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Assignment Expressions (Walrus), Formatting and Type Conversions, Object-Oriented Programming
- Difficulty: Medium

### 3) Reliable Strategy
- Separate assignment-expression semantics from normal assignment statements and check expression context validity.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Identify and fix the error in this code. Can you fix this by adding just one more character?

```
while input_str = input("Enter text: "):
    print(input_str)
```

#### Original Solution (as provided)
**Error**: The `=` operator in the while condition is invalid. Assignment statements cannot be used in conditions.

**Fix**: Replace `=` with `:=` (the walrus operator) to make it an assignment expression:

```
while input_str := input("Enter text: "):
    print(input_str)
```

Explanation: The walrus operator `:=` assigns the input to `input_str` and returns that value. The loop continues as long as the input is truthy (non-empty strings). An empty string will cause the loop to exit.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `while input_str = input("Enter text: "):` -> Iterates through data/state to build the final result step by step.
- `print(input_str)` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'While Loop with Assignment' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'While Loop with Assignment'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `assignment-expression`

### Related Topics
- Assignment Expressions (Walrus) (`../../01_Master_Topic_Map.md#assignment-expressions-walrus`)
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Midterm Problem Set 3 Problem 1: Assignment Expression Syntax (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-1-assignment-expression-syntax)
- Midterm Problem Set 3 Problem 2: Walrus Operator and Assignment (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-2-walrus-operator-and-assignment)
- Midterm Problem Set 3 Problem 3: Walrus Operator in Print statement (../Midterm_Problem_Sets_3/02_Solutions_with_Deep_Explanations.md#problem-3-walrus-operator-in-print-statement)

## Problem 5: Floor Division vs Int Conversion
<a id="problem-5-floor-division-vs-int-conversion"></a>

### 1) Plain-English Restatement
Solve `Floor Division vs Int Conversion` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Explain the difference between the `//` operator and `int` for division truncation.

```
>>> 2.9 // 1
>>> int(2.9 / 1)
>>> -2.9 // 1
>>> int(-2.9 / 1)
```

#### Original Solution (as provided)
Output:

```
2.0
2
-3.0
-2
```

**Explanation**: The key difference is in how they handle negative numbers:

- `//` is **floor division**: it rounds towards negative infinity.
- `int()` **truncates** towards zero.

For positive numbers, they behave the same way:

- `2.9 // 1 = 2.0` (floor division rounds down)
- `int(2.9 / 1) = 2` (truncates towards zero)

For negative numbers, they differ:

- `-2.9 // 1 = -3.0` (floor division rounds down to -3)
- `int(-2.9 / 1) = -2` (truncates towards zero to -2)

Also note that `//` returns a float when one operand is a float, while `int()` always returns an integer.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `>>> 2.9 // 1` -> Performs one of the required data/state transformations for this pattern.
- `>>> int(2.9 / 1)` -> Performs one of the required data/state transformations for this pattern.
- `>>> -2.9 // 1` -> Performs one of the required data/state transformations for this pattern.
- `>>> int(-2.9 / 1)` -> Performs one of the required data/state transformations for this pattern.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Floor Division vs Int Conversion' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Floor Division vs Int Conversion'.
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

## Problem 6: Boolean Type Conversions
<a id="problem-6-boolean-type-conversions"></a>

### 1) Plain-English Restatement
Solve `Boolean Type Conversions` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Formatting and Type Conversions, Object-Oriented Programming
- Difficulty: Easy

### 3) Reliable Strategy
- Decompose the prompt into input, transformation, and output checks; then test with edge cases.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
Explain the output of these expressions:

```
print(bool('False'))
print(bool(''))
print(bool(0.0))
print(bool([]))
```

#### Original Solution (as provided)
Output:

```
True
False
False
False
```

Explanation: In Python, an object is considered **falsy** if it is:

- `None`
- `False`
- Zero (0, 0.0, 0j)
- Empty sequences or collections (”, [], {}, (), set())

Anything else is **truthy**.

- `bool('False')` → **True**: The string `'False'` is non-empty, so it’s truthy (even though it contains the word “False”).
- `bool('')` → **False**: An empty string is falsy.
- `bool(0.0)` → **False**: Zero (as a float) is falsy.
- `bool([])` → **False**: An empty list is falsy.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print(bool('False'))` -> Displays the runtime output used for verification.
- `print(bool(''))` -> Displays the runtime output used for verification.
- `print(bool(0.0))` -> Displays the runtime output used for verification.
- `print(bool([]))` -> Displays the runtime output used for verification.

### 6) Common Mistakes and Edge Cases
- Mixing mutation with reassignment and assuming they are equivalent.
- Forgetting inclusive/exclusive range boundaries.
- Not testing empty input, single-item input, and negative/zero values where applicable.

### 7) Exam-Variant Practice
- Variant 1: Create a harder variant of 'Boolean Type Conversions' by adding one extra constraint and solve it.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 2: Design an input edge case that can break a naive solution to 'Boolean Type Conversions'.
  Outline: identify the core pattern first, then adapt only the changed constraint.
- Variant 3: Refactor the solution for readability while preserving behavior.
  Outline: identify the core pattern first, then adapt only the changed constraint.

### 8) Pattern Tag
- `type-conversion`

### Related Topics
- Formatting and Type Conversions (`../../01_Master_Topic_Map.md#formatting-and-type-conversions`)
- Object-Oriented Programming (`../../01_Master_Topic_Map.md#object-oriented-programming`)

### Related Problems
- Final Problem Set 1 Problem 1: Function Logger Decorator with Generators (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-1-function-logger-decorator-with-generators)
- Final Problem Set 1 Problem 2: Fibonacci Coroutine with Send (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-2-fibonacci-coroutine-with-send)
- Final Problem Set 1 Problem 3: Decorator Replacing Generator (../Final_Problem_Sets_1/02_Solutions_with_Deep_Explanations.md#problem-3-decorator-replacing-generator)

## Problem 7: String Format with Positional Arguments
<a id="problem-7-string-format-with-positional-arguments"></a>

### 1) Plain-English Restatement
Solve `String Format with Positional Arguments` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What will the output be?

```
print("{} {} {}".format("seven", "eight", "nine"))
```

#### Original Solution (as provided)
Output:

```
seven eight nine
```

Explanation: The `{}` placeholders are filled sequentially with the positional arguments in order. The first `{}` gets “seven”, the second gets “eight”, and the third gets “nine”.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print("{} {} {}".format("seven", "eight", "nine"))` -> Displays the runtime output used for verification.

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

## Problem 8: String Format with Repeated Indices
<a id="problem-8-string-format-with-repeated-indices"></a>

### 1) Plain-English Restatement
Solve `String Format with Repeated Indices` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What will the output be?

```
print("{0} is the first, {1} is the second, and {0} is the first again".format("one", "two"))
```

#### Original Solution (as provided)
Output:

```
one is the first, two is the second, and one is the first again
```

Explanation: The indices refer to the positional arguments. `{0}` refers to the first argument (“one”), `{1}` refers to the second argument (“two”). Since indices can be repeated, `{0}` appears twice and both refer to “one”.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print("{0} is the first, {1} is the second, and {0} is the first again".format("one", "two"))` -> Displays the runtime output used for verification.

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

## Problem 9: String Format Mixed Arguments
<a id="problem-9-string-format-mixed-arguments"></a>

### 1) Plain-English Restatement
Solve `String Format Mixed Arguments` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What will the output be?

```
print("{0}, {val1}, and {1}.".format("the penguin borrowed a ladder", "the kangaroo came by for a smoke", val1="the otter mugged me"))
```

#### Original Solution (as provided)
Output:

```
the penguin borrowed a ladder, the otter mugged me, and the kangaroo came by for a smoke.
```

Explanation: The format string uses a mix of positional and named arguments:

- `{0}` refers to the first positional argument: “the penguin borrowed a ladder”
- `{val1}` refers to the named keyword argument: “the otter mugged me”
- `{1}` refers to the second positional argument: “the kangaroo came by for a smoke”

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print("{0}, {val1}, and {1}.".format("the penguin borrowed a ladder", "the kangaroo came by for a smoke", val1="the otter mugged me"))` -> Displays the runtime output used for verification.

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

## Problem 10: String Format Named Arguments
<a id="problem-10-string-format-named-arguments"></a>

### 1) Plain-English Restatement
Solve `String Format Named Arguments` by producing the required output behavior from the given input constraints.

### 2) Tested Concepts and Difficulty
- Concepts: Functions and Parameter Passing, Formatting and Type Conversions
- Difficulty: Easy

### 3) Reliable Strategy
- Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.

### 4) Full Solution (Original + Optional Clean Variant)
#### Original Prompt
What will the output be?

```
print("{1} {0} {val1}".format("the penguin borrowed a ladder", "the kangaroo came by for a smoke", val1="the otter mugged me"))
```

#### Original Solution (as provided)
Output:

```
the kangaroo came by for a smoke the penguin borrowed a ladder the otter mugged me
```

Explanation: The format string uses positional and named arguments:

- `{1}` refers to the second positional argument: “the kangaroo came by for a smoke”
- `{0}` refers to the first positional argument: “the penguin borrowed a ladder”
- `{val1}` refers to the named keyword argument: “the otter mugged me”

The order in the format string determines the order in the output, not the order of arguments in the `.format()` call.

#### TA Correction
- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.

### 5) Step-by-Step Walkthrough
- `print("{1} {0} {val1}".format("the penguin borrowed a ladder", "the kangaroo came by for a smoke", val1="the otter mugged me"))` -> Displays the runtime output used for verification.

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
