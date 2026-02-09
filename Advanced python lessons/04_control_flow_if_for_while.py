"""
==============================================================================
CHAPTER 4: CONTROL FLOW - IF STATEMENTS, FOR LOOPS, AND WHILE LOOPS
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Write conditional statements using if, elif, else
2. Use comparison and logical operators
3. Understand and write for loops with range()
4. Understand and write while loops
5. Use break and continue to control loop execution
6. Choose the appropriate loop type for different situations
7. Trace through loop execution step by step

==============================================================================
HANDOUT ANSWERS COVERED IN THIS CHAPTER:
==============================================================================
- D) For loop: explain how it works, what range(5) does, what i is
- L) Explain the sum program with while loop and sentinel 'done'
    (with improvements: validation, floats, menu, error handling)

==============================================================================
THEORY NOTES: CONDITIONAL STATEMENTS (IF/ELIF/ELSE)
==============================================================================

Conditionals let your program make DECISIONS based on conditions.

BASIC SYNTAX:
    
    if condition:
        # code runs if condition is True
    elif another_condition:
        # code runs if first was False AND this is True
    else:
        # code runs if ALL conditions above were False

KEY POINTS:
- The condition must evaluate to True or False (boolean)
- Indentation is CRITICAL - it defines the block
- elif and else are optional
- You can have multiple elif blocks

COMPARISON OPERATORS:
┌─────────┬───────────────────────┬──────────────────────┐
│ Operator│ Meaning               │ Example              │
├─────────┼───────────────────────┼──────────────────────│
│   ==    │ Equal to              │ 5 == 5  → True       │
│   !=    │ Not equal to          │ 5 != 3  → True       │
│   <     │ Less than             │ 3 < 5   → True       │
│   >     │ Greater than          │ 5 > 3   → True       │
│   <=    │ Less than or equal    │ 5 <= 5  → True       │
│   >=    │ Greater than or equal │ 5 >= 3  → True       │
└─────────┴───────────────────────┴──────────────────────┘

LOGICAL OPERATORS:
┌─────────┬─────────────────────────────────────────────┐
│ Operator│ Meaning                                     │
├─────────┼─────────────────────────────────────────────│
│   and   │ True if BOTH sides are True                 │
│   or    │ True if EITHER side is True                 │
│   not   │ Inverts True↔False                          │
└─────────┴─────────────────────────────────────────────┘

Examples:
    x = 10
    (x > 5) and (x < 20)   → True (both conditions True)
    (x > 5) or (x > 100)   → True (at least one True)
    not (x > 5)            → False (inverts True to False)

==============================================================================
THEORY NOTES: FOR LOOPS (HANDOUT ANSWER D)
==============================================================================

HANDOUT ANSWER D: How does a for loop work?

A FOR LOOP repeats a block of code a specific number of times.

SYNTAX:
    for variable in sequence:
        # code to repeat

WHAT IS range()?
    range() creates a sequence of numbers.
    
    range(5) → generates 0, 1, 2, 3, 4  (5 numbers, starting at 0)
    range(1, 6) → generates 1, 2, 3, 4, 5  (start to end-1)
    range(0, 10, 2) → generates 0, 2, 4, 6, 8  (step by 2)
    
WHAT IS i?
    'i' is the LOOP VARIABLE. It takes on each value in the sequence, one at a time.
    
    for i in range(5):
        print(i)
    
    Execution trace:
    ┌─────────────────────────────────────────────────────────────────┐
    │ Iteration 1: i = 0  →  print(0)  →  output: 0                   │
    │ Iteration 2: i = 1  →  print(1)  →  output: 1                   │
    │ Iteration 3: i = 2  →  print(2)  →  output: 2                   │
    │ Iteration 4: i = 3  →  print(3)  →  output: 3                   │
    │ Iteration 5: i = 4  →  print(4)  →  output: 4                   │
    │ range exhausted → loop ends                                      │
    └─────────────────────────────────────────────────────────────────┘

WHY START AT 0?
    - Python uses "zero-indexing" (counting from 0)
    - range(5) gives 5 numbers: 0,1,2,3,4
    - This matches how lists are indexed (Chapter 7)


COMMON RANGE PATTERNS:
    range(n)        # 0 to n-1 (n iterations)
    range(1, n+1)   # 1 to n (if you want to count from 1)
    range(a, b)     # a to b-1
    range(a, b, s)  # a to b-1, stepping by s
    range(10, 0, -1) # 10, 9, 8, ..., 1 (counting down)

==============================================================================
THEORY NOTES: WHILE LOOPS
==============================================================================

A WHILE LOOP repeats as long as a condition is True.

SYNTAX:
    while condition:
        # code to repeat
        # (should eventually make condition False!)

DANGER: INFINITE LOOPS
    If the condition never becomes False, the loop runs forever!
    
    # INFINITE LOOP (BAD!):
    while True:
        print("Help!")  # Never stops!
    
    # Use Ctrl+C to stop a runaway program

WHEN TO USE WHILE VS FOR:
    - FOR loop: When you know how many times to repeat
    - WHILE loop: When you repeat until a condition changes
                  (unknown number of iterations)

SENTINEL VALUE PATTERN:
    A "sentinel" is a special value that signals "stop."
    
    while True:
        value = input("Enter value (or 'done' to stop): ")
        if value == 'done':  # Sentinel value
            break
        # process value

==============================================================================
THEORY NOTES: BREAK AND CONTINUE
==============================================================================

BREAK: Immediately exits the loop entirely
CONTINUE: Skips the rest of this iteration, continues to next

Example:
    for i in range(10):
        if i == 3:
            continue  # Skip printing 3
        if i == 7:
            break     # Stop the loop entirely at 7
        print(i)
    # Output: 0, 1, 2, 4, 5, 6

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

# ===========================================================================
# Example 1: IF/ELIF/ELSE demonstration
# ===========================================================================

def example_if_elif_else():
    """Demonstrates conditional statements with detailed tracing."""
    print("=== IF/ELIF/ELSE Demonstration ===\n")
    
    score = int(input("Enter your test score (0-100): "))
    
    print(f"\nYour score: {score}")
    print("Determining grade...\n")
    
    # Grade determination with detailed explanation
    if score >= 90:
        grade = "A"
        print(f"  Check: Is {score} >= 90? YES")
        print(f"  → Grade is A")
    elif score >= 80:
        grade = "B"
        print(f"  Check: Is {score} >= 90? NO")
        print(f"  Check: Is {score} >= 80? YES")
        print(f"  → Grade is B")
    elif score >= 70:
        grade = "C"
        print(f"  Check: Is {score} >= 90? NO")
        print(f"  Check: Is {score} >= 80? NO")
        print(f"  Check: Is {score} >= 70? YES")
        print(f"  → Grade is C")
    elif score >= 60:
        grade = "D"
        print(f"  Check: Is {score} >= 90? NO")
        print(f"  Check: Is {score} >= 80? NO")
        print(f"  Check: Is {score} >= 70? NO")
        print(f"  Check: Is {score} >= 60? YES")
        print(f"  → Grade is D")
    else:
        grade = "F"
        print(f"  All checks failed (score < 60)")
        print(f"  → Grade is F")
    
    print(f"\nFinal result: {score} = Grade {grade}")


# ===========================================================================
# Example 2: HANDOUT ANSWER D - For loop explanation with range()
# ===========================================================================

def example_for_loop_explanation():
    """
    HANDOUT ANSWER D:
    Explains how for loops work, what range(5) does, and what i is.
    """
    print("=== FOR LOOP EXPLANATION (Handout D) ===\n")
    
    print("Code: for i in range(5):")
    print("      print(i)")
    print()
    print("What is range(5)?")
    print("  range(5) generates the sequence: 0, 1, 2, 3, 4")
    print("  It creates 5 numbers, starting from 0")
    print()
    print("What is 'i'?")
    print("  'i' is the loop variable (also called iterator)")
    print("  It takes each value from range(5), one at a time")
    print()
    print("Step-by-step execution:")
    print("-" * 40)
    
    for i in range(5):
        print(f"  Iteration {i+1}: i = {i}  →  prints: {i}")
    
    print("-" * 40)
    print("Loop complete! (range exhausted)")
    
    print("\n" + "=" * 50)
    print("MORE RANGE EXAMPLES:")
    print("=" * 50)
    
    print("\nrange(3):")
    for i in range(3):
        print(f"  i = {i}")
    
    print("\nrange(1, 6):  # Start at 1, go up to (but not including) 6")
    for i in range(1, 6):
        print(f"  i = {i}")
    
    print("\nrange(0, 10, 2):  # Start at 0, step by 2")
    for i in range(0, 10, 2):
        print(f"  i = {i}")
    
    print("\nrange(5, 0, -1):  # Count down from 5 to 1")
    for i in range(5, 0, -1):
        print(f"  i = {i}")


# ===========================================================================
# Example 3: Multiple for loop examples
# ===========================================================================

def example_for_loop_patterns():
    """Shows common for loop patterns."""
    print("=== Common For Loop Patterns ===\n")
    
    # Pattern 1: Counting
    print("Pattern 1 - Counting:")
    for i in range(1, 6):
        print(f"  Count: {i}")
    
    # Pattern 2: Accumulating (summing)
    print("\nPattern 2 - Accumulating (sum of 1-5):")
    total = 0
    for i in range(1, 6):
        total = total + i
        print(f"  Adding {i}: total = {total}")
    print(f"  Final sum: {total}")
    
    # Pattern 3: Iterating over a string
    print("\nPattern 3 - Iterating over a string:")
    word = "Hello"
    for char in word:
        print(f"  Character: {char}")
    
    # Pattern 4: Using index and value
    print("\nPattern 4 - Numbered list:")
    colors = ["red", "green", "blue"]
    for i in range(len(colors)):
        print(f"  {i+1}. {colors[i]}")
    
    # Pattern 5: Nested loops
    print("\nPattern 5 - Multiplication table (1-3):")
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"  {i} × {j} = {i*j}")
        print()  # Blank line between rows


# ===========================================================================
# Example 4: While loop demonstration
# ===========================================================================

def example_while_loop():
    """Demonstrates while loops with tracing."""
    print("=== WHILE LOOP Demonstration ===\n")
    
    # Basic while loop with counter
    print("Basic counting while loop:")
    print("Code: while count < 5:")
    print("      print(count)")
    print("      count = count + 1")
    print()
    
    count = 0
    print("Execution trace:")
    while count < 5:
        print(f"  count = {count}, is {count} < 5? YES → print {count}")
        count = count + 1
    print(f"  count = {count}, is {count} < 5? NO → exit loop")
    print()
    
    # Countdown example
    print("\nCountdown example:")
    n = 5
    while n > 0:
        print(f"  {n}...")
        n = n - 1
    print("  Blastoff!")


# ===========================================================================
# Example 5: HANDOUT ANSWER L - Sum program with sentinel
# ===========================================================================

def example_sum_program_basic():
    """
    HANDOUT ANSWER L (Basic):
    The basic sum program with while loop and sentinel 'done'.
    """
    print("=== Sum Program with Sentinel (Handout L - Basic) ===\n")
    
    print("This program adds numbers until you type 'done'.")
    print("-" * 40)
    
    total = 0
    count = 0
    
    while True:
        user_input = input("Enter a number (or 'done' to finish): ")
        
        # Check for sentinel value
        if user_input == 'done':
            break  # Exit the loop
        
        # Convert and add
        number = float(user_input)
        total = total + number
        count = count + 1
        print(f"  Running total: {total}")
    
    print("-" * 40)
    print(f"Sum of {count} numbers: {total}")
    if count > 0:
        print(f"Average: {total / count:.2f}")


def example_sum_program_improved():
    """
    HANDOUT ANSWER L (Improved):
    Enhanced version with:
    - Input validation
    - Support for floats
    - Multiple operations (sum/diff/prod/div)
    - Graceful error handling
    - Loop menu and clean exit
    """
    print("=" * 50)
    print("  IMPROVED CALCULATOR (Handout L - Enhanced)")
    print("=" * 50)
    
    numbers = []  # Store all entered numbers
    
    # Input phase with validation
    print("\nEnter numbers (type 'done' when finished):")
    while True:
        user_input = input("  Number: ").strip()
        
        # Check for sentinel
        if user_input.lower() == 'done':
            if len(numbers) == 0:
                print("  No numbers entered!")
                continue
            break
        
        # Validate input
        try:
            number = float(user_input)
            numbers.append(number)
            print(f"  Added: {number} (Total entries: {len(numbers)})")
        except ValueError:
            print(f"  Error: '{user_input}' is not a valid number. Try again.")
    
    # Operation menu
    while True:
        print("\n" + "-" * 40)
        print("Choose an operation:")
        print("  1. Sum (add all)")
        print("  2. Difference (subtract from first)")
        print("  3. Product (multiply all)")
        print("  4. Average")
        print("  5. Show all numbers")
        print("  6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice == '1':
            # Sum
            result = sum(numbers)
            print(f"\nSum: {result}")
        
        elif choice == '2':
            # Difference
            result = numbers[0]
            for num in numbers[1:]:
                result = result - num
            print(f"\nDifference (starting from {numbers[0]}): {result}")
        
        elif choice == '3':
            # Product
            result = 1
            for num in numbers:
                result = result * num
            print(f"\nProduct: {result}")
        
        elif choice == '4':
            # Average
            average = sum(numbers) / len(numbers)
            print(f"\nAverage of {len(numbers)} numbers: {average:.2f}")
        
        elif choice == '5':
            # Show all
            print(f"\nYour numbers: {numbers}")
        
        elif choice == '6':
            print("\nThank you for using the calculator!")
            break
        
        else:
            print("\nInvalid choice. Please enter 1-6.")


# ===========================================================================
# Example 6: Break and Continue
# ===========================================================================

def example_break_continue():
    """Demonstrates break and continue statements."""
    print("=== Break and Continue Demonstration ===\n")
    
    # Break example
    print("BREAK example - Stop at 5:")
    print("Code: if i == 5: break")
    for i in range(10):
        if i == 5:
            print(f"  i = {i} → BREAK! Exiting loop.")
            break
        print(f"  i = {i}")
    print("  (Loop exited early)\n")
    
    # Continue example
    print("CONTINUE example - Skip multiples of 3:")
    print("Code: if i % 3 == 0: continue")
    for i in range(10):
        if i % 3 == 0:
            print(f"  i = {i} → CONTINUE! Skipping.")
            continue
        print(f"  i = {i}")
    print("  (Loop completed, but some iterations skipped)")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================

EASY (Problems 1-4):
"""

def practice_1_positive_negative_zero():
    """
    EASY - Problem 1: Number Classifier
    Ask for a number.
    Print whether it's positive, negative, or zero.
    
    Example:
    Enter a number: -5
    -5 is negative
    """
    # YOUR CODE HERE
    pass


def practice_2_count_to_n():
    """
    EASY - Problem 2: Count to N
    Ask for a positive integer n.
    Print all numbers from 1 to n.
    
    Example:
    Enter n: 5
    1
    2
    3
    4
    5
    """
    # YOUR CODE HERE
    pass


def practice_3_sum_1_to_n():
    """
    EASY - Problem 3: Sum 1 to N
    Ask for n.
    Calculate the sum of all numbers from 1 to n.
    Show the running total as you go.
    
    Example:
    Enter n: 5
    1 + 2 + 3 + 4 + 5 = 15
    """
    # YOUR CODE HERE
    pass


def practice_4_even_numbers():
    """
    EASY - Problem 4: Even Numbers
    Print all even numbers from 2 to 20.
    
    Expected output:
    2 4 6 8 10 12 14 16 18 20
    """
    # YOUR CODE HERE
    pass


"""
MEDIUM (Problems 5-7):
"""

def practice_5_factorial():
    """
    MEDIUM - Problem 5: Factorial Calculator
    Ask for n.
    Calculate n! = n × (n-1) × (n-2) × ... × 1
    
    Example:
    Enter n: 5
    5! = 5 × 4 × 3 × 2 × 1 = 120
    
    Note: 0! = 1 by definition
    """
    # YOUR CODE HERE
    pass


def practice_6_number_guessing():
    """
    MEDIUM - Problem 6: Number Guessing Game
    Generate a random number 1-10.
    Let user guess until they get it right.
    Give hints (too high/too low).
    Count guesses.
    
    Example:
    I'm thinking of a number 1-10.
    Guess: 5
    Too low!
    Guess: 8
    Too high!
    Guess: 7
    Correct! You got it in 3 guesses.
    
    Hint: import random; num = random.randint(1, 10)
    """
    # YOUR CODE HERE
    pass


def practice_7_fizzbuzz():
    """
    MEDIUM - Problem 7: FizzBuzz
    Print numbers 1-30.
    For multiples of 3, print "Fizz" instead.
    For multiples of 5, print "Buzz" instead.
    For multiples of both 3 AND 5, print "FizzBuzz".
    
    Expected output:
    1
    2
    Fizz
    4
    Buzz
    Fizz
    7
    8
    Fizz
    Buzz
    11
    Fizz
    13
    14
    FizzBuzz
    ... etc
    """
    # YOUR CODE HERE
    pass


"""
HARD (Problems 8-10):
"""

def practice_8_prime_checker():
    """
    HARD - Problem 8: Prime Number Checker
    Ask for a number.
    Determine if it's prime (only divisible by 1 and itself).
    
    Example:
    Enter a number: 17
    17 is prime!
    
    Enter a number: 12
    12 is not prime (divisible by 2)
    
    Hint: Check if any number from 2 to n-1 divides n evenly
    """
    # YOUR CODE HERE
    pass


def practice_9_multiplication_table():
    """
    HARD - Problem 9: Multiplication Table
    Ask for n.
    Print an n×n multiplication table.
    
    Example for n=5:
        1   2   3   4   5
        2   4   6   8  10
        3   6   9  12  15
        4   8  12  16  20
        5  10  15  20  25
    
    Hint: Nested loops, formatted width
    """
    # YOUR CODE HERE
    pass


def practice_10_collatz():
    """
    HARD - Problem 10: Collatz Conjecture
    Ask for a positive integer.
    Apply these rules until you reach 1:
    - If even: divide by 2
    - If odd: multiply by 3 and add 1
    
    Count and display each step.
    
    Example:
    Enter number: 6
    Step 1: 6 → 3 (even, divide by 2)
    Step 2: 3 → 10 (odd, 3×3+1)
    Step 3: 10 → 5 (even, divide by 2)
    Step 4: 5 → 16 (odd, 3×5+1)
    Step 5: 16 → 8 (even)
    Step 6: 8 → 4 (even)
    Step 7: 4 → 2 (even)
    Step 8: 2 → 1 (even)
    Reached 1 in 8 steps!
    """
    # YOUR CODE HERE
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_positive_negative_zero():
    """Solution for Problem 1"""
    num = float(input("Enter a number: "))
    
    if num > 0:
        print(f"{num} is positive")
    elif num < 0:
        print(f"{num} is negative")
    else:
        print(f"{num} is zero")


def solution_2_count_to_n():
    """Solution for Problem 2"""
    n = int(input("Enter n: "))
    
    for i in range(1, n + 1):
        print(i)


def solution_3_sum_1_to_n():
    """Solution for Problem 3"""
    n = int(input("Enter n: "))
    
    total = 0
    parts = []
    
    for i in range(1, n + 1):
        total += i
        parts.append(str(i))
    
    print(" + ".join(parts) + f" = {total}")


def solution_4_even_numbers():
    """Solution for Problem 4"""
    for i in range(2, 21, 2):
        print(i, end=" ")
    print()  # Newline at end


def solution_5_factorial():
    """Solution for Problem 5"""
    n = int(input("Enter n: "))
    
    if n == 0:
        print("0! = 1")
    else:
        factorial = 1
        parts = []
        
        for i in range(n, 0, -1):
            factorial *= i
            parts.append(str(i))
        
        print(f"{n}! = {' × '.join(parts)} = {factorial}")


def solution_6_number_guessing():
    """Solution for Problem 6"""
    import random
    
    secret = random.randint(1, 10)
    guesses = 0
    
    print("I'm thinking of a number 1-10.")
    
    while True:
        guess = int(input("Guess: "))
        guesses += 1
        
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You got it in {guesses} guesses.")
            break


def solution_7_fizzbuzz():
    """Solution for Problem 7"""
    for i in range(1, 31):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


def solution_8_prime_checker():
    """Solution for Problem 8"""
    n = int(input("Enter a number: "))
    
    if n < 2:
        print(f"{n} is not prime")
    else:
        is_prime = True
        divisor = None
        
        for i in range(2, n):
            if n % i == 0:
                is_prime = False
                divisor = i
                break
        
        if is_prime:
            print(f"{n} is prime!")
        else:
            print(f"{n} is not prime (divisible by {divisor})")


def solution_9_multiplication_table():
    """Solution for Problem 9"""
    n = int(input("Enter n: "))
    
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(f"{i * j:4}", end="")
        print()  # Newline after each row


def solution_10_collatz():
    """Solution for Problem 10"""
    n = int(input("Enter number: "))
    
    step = 0
    while n != 1:
        step += 1
        old_n = n
        
        if n % 2 == 0:
            n = n // 2
            reason = "even, divide by 2"
        else:
            n = 3 * n + 1
            reason = f"odd, 3×{old_n}+1"
        
        print(f"Step {step}: {old_n} → {n} ({reason})")
    
    print(f"Reached 1 in {step} steps!")


"""
==============================================================================
COMMON MISTAKES AND DEBUGGING TIPS
==============================================================================

MISTAKE 1: Using = instead of == in conditions
    if x = 5:    # SyntaxError! This is assignment
    if x == 5:   # Correct! This is comparison

MISTAKE 2: Off-by-one errors with range
    range(5)     # 0, 1, 2, 3, 4 (NOT 5!)
    range(1, 5)  # 1, 2, 3, 4 (NOT including 5!)
    
    # To include 5:
    range(1, 6)  # 1, 2, 3, 4, 5

MISTAKE 3: Infinite while loops
    i = 0
    while i < 5:
        print(i)
        # Forgot to increment i! Loop never ends!
    
    # Fix:
    i = 0
    while i < 5:
        print(i)
        i = i + 1  # Don't forget this!

MISTAKE 4: Indentation errors
    if x > 0:
    print("positive")  # IndentationError! Must be indented
    
    if x > 0:
        print("positive")  # Correct

MISTAKE 5: Using 'or' incorrectly
    # Wrong:
    if x == 1 or 2 or 3:  # Always True! (2 and 3 are truthy)
    
    # Correct:
    if x == 1 or x == 2 or x == 3:
    # Or better:
    if x in [1, 2, 3]:

MISTAKE 6: Modifying list while iterating
    # This can cause unexpected behavior
    for item in my_list:
        if condition:
            my_list.remove(item)  # Dangerous!

DEBUGGING TIP: Add print statements to trace variables
    for i in range(n):
        print(f"DEBUG: i = {i}")  # See what's happening
        # ... rest of code

==============================================================================
END-OF-CHAPTER MINI-PROJECT: PASSWORD VALIDATOR
==============================================================================

PROJECT SPECIFICATION:
Create a password strength checker and validator.

Requirements:
1. Ask user to create a password
2. Check password meets ALL these criteria:
   - At least 8 characters long
   - Contains at least one uppercase letter
   - Contains at least one lowercase letter
   - Contains at least one digit
   - Contains at least one special character (!@#$%^&*)

3. If password fails, explain which requirements failed
4. Loop until user enters a valid password
5. Show password strength: Weak/Medium/Strong based on how many
   characters beyond minimum

6. Once valid, ask user to confirm password (must match exactly)
"""

def mini_project_password_validator():
    """
    Mini-project solution: Password Validator
    """
    print("=" * 50)
    print("       PASSWORD CREATOR AND VALIDATOR")
    print("=" * 50)
    
    special_chars = "!@#$%^&*"
    
    while True:
        print("\nPassword requirements:")
        print("  • At least 8 characters")
        print("  • At least one uppercase letter (A-Z)")
        print("  • At least one lowercase letter (a-z)")
        print("  • At least one digit (0-9)")
        print("  • At least one special character (!@#$%^&*)")
        
        password = input("\nCreate password: ")
        
        # Check all requirements
        errors = []
        
        if len(password) < 8:
            errors.append(f"  ✗ Too short ({len(password)} chars, need 8+)")
        else:
            print(f"  ✓ Length OK ({len(password)} characters)")
        
        # Check for uppercase
        has_upper = False
        for char in password:
            if char.isupper():
                has_upper = True
                break
        if not has_upper:
            errors.append("  ✗ Missing uppercase letter")
        else:
            print("  ✓ Has uppercase letter")
        
        # Check for lowercase
        has_lower = False
        for char in password:
            if char.islower():
                has_lower = True
                break
        if not has_lower:
            errors.append("  ✗ Missing lowercase letter")
        else:
            print("  ✓ Has lowercase letter")
        
        # Check for digit
        has_digit = False
        for char in password:
            if char.isdigit():
                has_digit = True
                break
        if not has_digit:
            errors.append("  ✗ Missing digit")
        else:
            print("  ✓ Has digit")
        
        # Check for special character
        has_special = False
        for char in password:
            if char in special_chars:
                has_special = True
                break
        if not has_special:
            errors.append(f"  ✗ Missing special character ({special_chars})")
        else:
            print("  ✓ Has special character")
        
        # Report errors
        if errors:
            print("\nPassword REJECTED. Fix these issues:")
            for error in errors:
                print(error)
            continue
        
        # Password passed! Check strength
        print("\n✓ Password meets all requirements!")
        
        extra_chars = len(password) - 8
        if extra_chars >= 8:
            strength = "STRONG"
        elif extra_chars >= 4:
            strength = "MEDIUM"
        else:
            strength = "ACCEPTABLE"
        
        print(f"Password strength: {strength}")
        
        # Confirm password
        confirm = input("\nConfirm password: ")
        
        if confirm == password:
            print("\n" + "=" * 50)
            print("  PASSWORD SET SUCCESSFULLY!")
            print("=" * 50)
            break
        else:
            print("\nPasswords don't match! Try again.")


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Concepts Learned:
1. if/elif/else for making decisions
2. Comparison operators: ==, !=, <, >, <=, >=
3. Logical operators: and, or, not
4. for loops with range() for counted iteration
5. while loops for condition-based repetition
6. break (exit loop) and continue (skip iteration)
7. Sentinel values for input loops

Handout Answers Covered:
- D) For loops, range(), loop variable explanation
- L) Sum program with sentinel and improvements

Next Chapter Preview:
We'll learn about functions - how to organize code into reusable blocks
and practice good decomposition of problems into smaller pieces.

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 4: CONTROL FLOW - IF STATEMENTS, FOR LOOPS, WHILE LOOPS")
    print("=" * 70)
    print()
    
    print("--- Handout D: For Loop Explanation ---")
    example_for_loop_explanation()
    print()
    
    print("--- For Loop Patterns ---")
    example_for_loop_patterns()
    print()
    
    print("--- While Loop Demo ---")
    example_while_loop()
    print()
    
    print("--- Break and Continue ---")
    example_break_continue()
    print()
    
    print("=" * 70)
    print("Interactive functions available:")
    print("  example_if_elif_else()")
    print("  example_sum_program_basic()      # Handout L basic")
    print("  example_sum_program_improved()   # Handout L enhanced")
    print("  mini_project_password_validator()")
    print("=" * 70)
